//! Signer-attributed, immutable commitment registry. Not a proof verifier,
//! authorization gate, or oracle. No trade or code execution instructions.
use solana_program::{
    account_info::{next_account_info, AccountInfo},
    clock::Clock,
    entrypoint::ProgramResult,
    hash::hashv,
    program::invoke_signed,
    program_error::ProgramError,
    pubkey::Pubkey,
    rent::Rent,
    system_instruction, system_program,
    sysvar::Sysvar,
};

#[cfg(not(feature = "no-entrypoint"))]
solana_program::entrypoint!(process_instruction);

// v1 layouts: intent = version, authority, action digest, registration slot.
// receipt = version, authority, action digest, result digest, outcome,
// Witness commitment, registration slot. All digests are 32 raw bytes.
pub const INTENT_LEN: usize = 73;
pub const RECEIPT_LEN: usize = 138;
const INTENT_SEED: &[u8] = b"lean-intent-v1";
const RECEIPT_SEED: &[u8] = b"lean-receipt-v1";

fn hex_bytes(bytes: &[u8; 32]) -> [u8; 64] {
    let alphabet = b"0123456789abcdef";
    let mut result = [0; 64];
    for (i, b) in bytes.iter().enumerate() {
        result[2*i] = alphabet[(b >> 4) as usize];
        result[2*i+1] = alphabet[(b & 15) as usize];
    }
    result
}

fn outcome_label(outcome: u8) -> Result<&'static [u8], ProgramError> {
    match outcome {
        0 => Ok(b"denied"),
        1 => Ok(b"simulated"),
        2 => Ok(b"failed"),
        3 => Ok(b"unknown"),
        _ => Err(ProgramError::InvalidInstructionData),
    }
}

pub fn witness_commitment(action: &[u8; 32], outcome: u8, result: &[u8; 32])
    -> Result<[u8; 32], ProgramError> {
    let label = outcome_label(outcome)?;
    Ok(hashv(&[
        b"clawd.lean.offline-receipt.v1\n[\"", &hex_bytes(action),
        b"\",\"", label, b"\",\"", &hex_bytes(result), b"\"]",
    ]).to_bytes())
}

fn create_record<'a>(
    program_id: &Pubkey, authority: &AccountInfo<'a>, record: &AccountInfo<'a>,
    system: &AccountInfo<'a>, seed: &[u8], action: &[u8; 32], len: usize,
) -> ProgramResult {
    if !authority.is_signer || !authority.is_writable {
        return Err(ProgramError::MissingRequiredSignature);
    }
    if *system.key != system_program::ID || !record.is_writable {
        return Err(ProgramError::InvalidArgument);
    }
    let (expected, bump) = Pubkey::find_program_address(
        &[seed, authority.key.as_ref(), action], program_id);
    if expected != *record.key {
        return Err(ProgramError::InvalidSeeds);
    }
    if record.owner != &system_program::ID || !record.data_is_empty() {
        return Err(ProgramError::AccountAlreadyInitialized);
    }
    // Handle a prefunded PDA without treating deposits as initialization.
    let rent = Rent::get()?.minimum_balance(len);
    let needed = rent.saturating_sub(record.lamports());
    if needed > 0 {
        solana_program::program::invoke(
            &system_instruction::transfer(authority.key, record.key, needed),
            &[authority.clone(), record.clone(), system.clone()],
        )?;
    }
    let bump_seed = [bump];
    let seeds: &[&[u8]] = &[seed, authority.key.as_ref(), action, &bump_seed];
    invoke_signed(
        &system_instruction::allocate(record.key, len as u64),
        &[record.clone(), system.clone()], &[seeds],
    )?;
    invoke_signed(
        &system_instruction::assign(record.key, program_id),
        &[record.clone(), system.clone()], &[seeds],
    )?;
    Ok(())
}

pub fn process_instruction(
    program_id: &Pubkey, accounts: &[AccountInfo], data: &[u8],
) -> ProgramResult {
    let (opcode, payload) = data.split_first().ok_or(ProgramError::InvalidInstructionData)?;
    match (*opcode, payload.len()) {
        (0, 32) => {
            let action: [u8; 32] = payload.try_into().map_err(|_| ProgramError::InvalidInstructionData)?;
            let iter = &mut accounts.iter();
            let authority = next_account_info(iter)?;
            let intent = next_account_info(iter)?;
            let system = next_account_info(iter)?;
            if iter.next().is_some() { return Err(ProgramError::InvalidArgument); }
            create_record(program_id, authority, intent, system, INTENT_SEED, &action, INTENT_LEN)?;
            let mut out = intent.try_borrow_mut_data()?;
            out[0] = 1;
            out[1..33].copy_from_slice(authority.key.as_ref());
            out[33..65].copy_from_slice(&action);
            out[65..73].copy_from_slice(&Clock::get()?.slot.to_le_bytes());
            Ok(())
        }
        (1, 65) => {
            let action: [u8; 32] = payload[..32].try_into().map_err(|_| ProgramError::InvalidInstructionData)?;
            let result: [u8; 32] = payload[32..64].try_into().map_err(|_| ProgramError::InvalidInstructionData)?;
            let outcome = payload[64];
            let commitment = witness_commitment(&action, outcome, &result)?;
            let iter = &mut accounts.iter();
            let authority = next_account_info(iter)?;
            let intent = next_account_info(iter)?;
            let receipt = next_account_info(iter)?;
            let system = next_account_info(iter)?;
            if iter.next().is_some() { return Err(ProgramError::InvalidArgument); }
            let (expected, _) = Pubkey::find_program_address(
                &[INTENT_SEED, authority.key.as_ref(), &action], program_id);
            if intent.key != &expected || intent.owner != program_id {
                return Err(ProgramError::InvalidAccountData);
            }
            {
                let previous = intent.try_borrow_data()?;
                if previous.len() != INTENT_LEN || previous[0] != 1
                    || &previous[1..33] != authority.key.as_ref()
                    || previous[33..65] != action {
                    return Err(ProgramError::InvalidAccountData);
                }
            }
            create_record(program_id, authority, receipt, system, RECEIPT_SEED, &action, RECEIPT_LEN)?;
            let mut out = receipt.try_borrow_mut_data()?;
            out[0] = 1;
            out[1..33].copy_from_slice(authority.key.as_ref());
            out[33..65].copy_from_slice(&action);
            out[65..97].copy_from_slice(&result);
            out[97] = outcome;
            out[98..130].copy_from_slice(&commitment);
            out[130..138].copy_from_slice(&Clock::get()?.slot.to_le_bytes());
            Ok(())
        }
        _ => Err(ProgramError::InvalidInstructionData),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn witness_encoding_matches_canonical_json() {
        let a = [0xab; 32];
        let r = [0xcd; 32];
        let input = format!("clawd.lean.offline-receipt.v1\n[\"{}\",\"simulated\",\"{}\"]",
            "ab".repeat(32), "cd".repeat(32));
        assert_eq!(witness_commitment(&a, 1, &r).unwrap(),
            hashv(&[input.as_bytes()]).to_bytes());
        assert_ne!(witness_commitment(&a, 0, &r).unwrap(),
            witness_commitment(&a, 1, &r).unwrap());
        assert!(witness_commitment(&a, 4, &r).is_err());
    }

    #[test]
    fn reject_invalid_instruction_before_accounts() {
        let id = Pubkey::new_unique();
        assert_eq!(process_instruction(&id, &[], &[0]), Err(ProgramError::InvalidInstructionData));
        assert_eq!(process_instruction(&id, &[], &[2]), Err(ProgramError::InvalidInstructionData));
    }
}
