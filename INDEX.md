# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `sfTicketCount` | ticket_count_field
- C02 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `temINVALID_COUNT` | invalid_count
- C03 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `maxValidCount` | max_valid_count
- C04 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `isTicket` | is_ticket
- C05 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `curTicketCount` | current_ticket_count
- C06 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `tecDIR_FULL` | dir_full
- C07 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `tecINSUFFICIENT_RESERVE` | insufficient_reserve
- C08 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `firstTicketSeq` | first_ticket_seq
- C09 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `keylet::ticket` | ticket_keylet
- C10 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `sfTicketSequence` | ticket_sequence_field
- C11 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `dirInsert` | owner_dir_insert
- C12 | src/xrpld/app/tx/detail/CreateTicket.cpp:1-300 | `CreateTicket::doApply` | doapply_creates

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256, .github/workflows/evidence.yml, .github/workflows/tamper.yml.
