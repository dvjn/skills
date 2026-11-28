# Deviations from Shape Up

Where this skill departs from Basecamp's book (https://basecamp.com/shapeup) or leaves part of it out, and why. Keep it current: when the process changes, add, edit or remove the row in the same change. Close checks this file against how each cycle ran.

## Changed

| Area | The book | Here | Why |
|---|---|---|---|
| Team | Betting table, shapers, builders and QA are different people; a tiny team can drop most of the structure (Appendix: Adjust to your size). | One owner holds every role and agents build. The structure stays; where a step needs a second person, the agent supplies the other side (kickoff questions, the challenge at the betting table). | One process to learn; the skill does the bookkeeping. |
| Backlog | No central backlog; whoever wants an idea back lobbies for it again (ch. 7). | One Backlog on the board holds ideas, pitches, bugs and chores. | One place to see and file everything; expiry keeps it from piling up. |
| Unpicked pitches | Let go (ch. 7). | Kept until they expire after three cycles, then turned back into ideas. | Shaping is costly to redo. |
| Bugs | Nothing special; fixed in cool-down or pitched (ch. 8). | A tracked type that expires after three cycles. | Bugs stay visible; expiry keeps the list to what still matters. |
| Milestones | The roadmap stays "in our heads" (ch. 8). | A milestone task linked to every ticket that serves it. | Long-term goals need tracking. Milestones commit nothing; bets stay one cycle at a time. |
| Cool-down | Free time, nothing tracked (ch. 8). | Cool-down notes filed during the cycle; taken work moves across the board. | A reminder, not a commitment. |
| Hill | A dot placed freely on the curve (ch. 13). | Five board columns, with a written bar per column and kind of scope. | The board has no hill chart; columns give a dated position, and the bars make a proposed move checkable. |
| Who moves the hill | The builders place their own dots (ch. 13). | Only the owner approves uphill moves, ⛰️ Top included. The agent makes downhill moves and reports them. | In the first trial cycle, agents moved every scope to Finishing on their own with unsettled UI, and the owner reset them all. |
| Cuts | Scope hammering is the builders' call (ch. 14). | Every cut of anything the owner can see, `~` items included, takes the owner's explicit yes, naming what stops working. A brief's "assume" never covers a cut. | An unapproved cut removed a working path in the trial cycle. |
| Capacity | A team takes one Big batch or several Small ones (ch. 8). | A limit on bets open at once, set in the working agreement (default 3). | Agents shrink build time, not the owner's review and judgement. |
| Shipping | The team ships at the end of the cycle (ch. 10, 14). | One branch and pull request per scope, landing per the project's landing rule; each scope is Done on merge, and the bet ships when its must-have scopes are Done. | Each scope is reviewed and accepted on its own; the pull request is the technical record. |
| QA | A QA person joins near the end, and finds nice-to-haves (ch. 14). | Agent review and QA run inside each scope's build; the owner's acceptance in the review environment is the gate, ticked on the scope. | The owner is the one reviewer that matters; agents do the legwork. |
| Cycle length | Six weeks and two of cool-down (ch. 8). | Set per project and read from the cycle tasks; the cool-down can be open. Indicator thresholds scale with the length. | A solo product with agents moves faster; fixed-day thresholds fire for everything in a one-week cycle. |
| Progress counts | Counting tasks doesn't show progress (ch. 13). | Bets shipped of total in the compass. | One count at the bet level; scopes are read from the hill. |

## Added

| Area | Here | Why |
|---|---|---|
| Designer step | A user-facing scope needs a draft the owner reacted to before 🧪 Validated, and an approved design before 🔨 Building. | UI settled at Finishing was the trial cycle's main lesson. |
| Top bar per kind | Code: a probe of the hardest case, nothing faked. UI: an approved draft and a known approach. | "No unknowns" means different evidence for different work; written bars make it checkable. |
| Whose move | The assignee is whoever acts next; the owner's assigned list is their review queue. Every reassignment carries a comment. | The owner works async from the board rather than from chat. |
| Sign-off checklist | Design approved, Cuts confirmed, Accepted, one owner tick each, in every user-facing scope. | Approvals were lost in chat; ticks make them visible and reopenable. |
| Owner queue | The compass names the single next decision for the owner. | One decision at a time keeps the owner's attention on what unblocks the most. |
| Ticket comments | DECISION, "Ready for …", "Changes requested" and "Shipped", in product terms, posted once settled. Evidence, plans and drafts stay with the agent. | The ticket is the owner's context, not the agent's notebook. |
| Close process check | Close compares this file with how the cycle ran and lists rules held elsewhere that contradict the skill. | In the trial cycle the real rules drifted into memory, and none reached this file. |
| Titles | Rules per ticket kind (`kaneo`). The book asks only that scope names be unique and not grab bags (ch. 12). | Bugs and chores outlive any one bet. |
| Expiry | Pitches and bugs go stale after three cycles. | Keeps the central Backlog honest. |
| Refine | A wizard for tending tickets, with one go-ahead at the end. | A central Backlog needs tending. |
| Existing work | A pitch section listing branches, prototypes and partial work. | With agents, code often exists before anyone shapes it; it sets the appetite instead of skipping the table. |
| Spikes | A throwaway prototype built by an agent during shaping to settle a rabbit hole. The book decides, cuts or asks an expert (ch. 5). | Agents make a spike cheaper than finding the hole mid-cycle. |
| No-gos minimum | At least one per pitch, ideally three. | Agents build whatever is not ruled out. |
| Challenge | At the betting table, the agent challenges each pitch before it's weighed. | Agents build a wrong premise as fast as a right one. |
| Breaker note | A broken bet carries a note on what was unclear; reshaping starts from it. | A bet that didn't converge usually means shaping missed something. |
| Changing a bet | A foreseen problem is retired as an unknown first; an approach change is a DECISION; a change to problem, appetite or no-gos is the owner's rebet. The book has no mid-cycle rebet (ch. 10). | A change of course needs an owner and a record. |
| Indicators | Named signals with thresholds. | The book reads the hill by eye; a written list reads the same every time. |

## Left out

| Area | The book | Status |
|---|---|---|
| Team composition | One designer and one or two programmers per bet (ch. 8). | Roles collapse onto the owner; agents are briefed per role through `deliver-work`. |
| Reading pitches ahead | Pitches read before the betting table (ch. 6, 8). | Read together at the table. |
| Hill history view | Snapshots of the hill over time (ch. 13). | Every move is dated on the board; the view comes later. |
| Layer cakes and icebergs | Scope shapes (ch. 12). | A tip in the kickoff ritual. |
