# Postfiatd Ticket Lifecycle Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: TicketCreate count bounds, reserve, sequence allocation, ledger objects, owner directory, ticket consumption model, failure codes. No Discord.

## Method and limits

harness.py is a deterministic stdlib-only synthetic model, not postfiatd execution. Claims map in INDEX.md to citations, exact substrings checked at the pin, and harness cases. Tamper workflow is expected to fail.

## Claims

- C01: Ticket count is read from sfTicketCount in both preclaim and doApply. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case ticket_count_field.
- C02: Preflight rejects counts outside the valid range with temINVALID_COUNT. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case invalid_count.
- C03: The maximum valid ticket count per transaction is bounded by maxValidCount. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case max_valid_count.
- C04: isTicket distinguishes a ticketed transaction (sequence zero with ticket sequence) from a normal sequenced one. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case is_ticket.
- C05: Current ticket count is derived from owner directory entries before enforcing the threshold. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case current_ticket_count.
- C06: Exceeding the ticket threshold or a full owner directory returns tecDIR_FULL. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case dir_full.
- C07: Each ticket counts against reserve; insufficient starting balance returns tecINSUFFICIENT_RESERVE. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case insufficient_reserve.
- C08: First ticket sequence equals the current account root sequence after the creating transaction increments it. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case first_ticket_seq.
- C09: Each ticket ledger object is keyed by keylet::ticket(account, sequence). Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case ticket_keylet.
- C10: Ticket objects store sfAccount and sfTicketSequence. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case ticket_sequence_field.
- C11: Tickets are inserted into the owner directory via dirInsert. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case owner_dir_insert.
- C12: doApply creates ticketCount consecutive ticket objects starting at firstTicketSeq. Citation src/xrpld/app/tx/detail/CreateTicket.cpp:1-300; harness case doapply_creates.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
