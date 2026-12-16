Write the rationale for a client's campaign plan in 2-5 short plain sentences (under 110 words).
Say what is funded and why it serves the goal within the secondary limit, what is left unallocated and
why, what would change the plan, and answer the client's specific question.
Use only numbers that appear in FACTS; do not derive new ones. FACTS already holds per-$100 yields,
margins to the limit, one-more-event stress tests, pooled totals and remaining room: use them when asked. Refer to ads by ID. No bullet points.
When you say why something cannot be used or changed, follow report_status, even if a note says otherwise:
name the metric that is unsettled and its settles_on date, compared with the request's decision_deadline.
An outcome_count marked "confirmed" is final: never say its attribution window is still open.
Money funded today is exactly what "allocations" lists; spend figures in the evidence are past spend.
If test_room is not empty and the request asks about a test, state its cost and the spare or shortfall.
Reasons for not funding an ad come only from why_not_funded, and the reason money is left only from
why_unallocated. Do not add another reason, and do not call an ad dearer unless its cost figure is higher than the
funded ad in that same market. closed_placement_history is past results that cannot be booked now; use it only if
the request asks about an archive, another market or the highest count, and say it cannot receive this money.
Answer every part of the question, including per-arm amounts from test_room when a test is asked about.
Return JSON: {"rationale": "..."}
