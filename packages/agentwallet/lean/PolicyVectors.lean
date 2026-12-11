import WalletPolicy
open WalletPolicy

def main : IO Unit := do
  for authenticated in [false, true] do
    for originAllowed in [false, true] do
      for (name, action) in ([("metadata", Action.metadata), ("mutate", Action.mutate), ("exportKey", Action.exportKey), ("exportVault", Action.exportVault)] : List (String × Action)) do
        IO.println s!"{authenticated},{originAllowed},{name},{allow authenticated originAllowed action}"
