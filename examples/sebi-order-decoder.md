# Example — sebi-order-decoder

**Source:** SEBI Final Order WTM/AS/ISD/ISD-SEC-6/32384/2026-27, *In the matter of front running by Ashok Maheshwari and others* (78 pages). https://www.sebi.gov.in/sebi_data/attachdocs/apr-2026/ORDER_1777280021.pdf
**Test-run date:** 13-Dec-2026

---

## 1. Status
- **Final order** under SEBI Act ss. 11, 11B (cover page). Interim Order-cum-SCN was dated 26-Apr-2024 (para 1).
- Noticees 5–8 appealed the interim order to SAT; SAT stayed it for them on deposit (paras 6, 8). The operative part does not mention a further appeal. The final order can be appealed to SAT (normally within 45 days of receipt).
- ⚠ The order date was not visible in the text read. The file is from SEBI's April 2026 folder.

## 2. The story in 5 lines
A dealer at Kotak Securities placed orders for a big PMS client, Unifi Capital (para 2a). Before he placed them, he sent the order details by Telegram and WhatsApp to a sub-broker (paras 3, 54). The sub-broker traded just before the big orders, using his own, family and other people's accounts (paras 71–74). The profits came back to the dealer in cash, less 15% (para 2f). SEBI found about ₹1.30 crore in wrongful gains (para 3vi), banned 8 noticees and ordered them to pay back the money with interest and penalties (para 151).

## 3. Timeline
| Date | Event |
|---|---|
| 01-Apr-2021 → 31-May-2022 | Investigation period (para 1) |
| 26-Apr-2024 | Interim order: ₹1.30 crore impounded, trading ban (paras 1, 4) |
| Jun–Aug 2024 | SAT stays interim order for N5–N8 on deposit (para 6) |
| 06-Aug-2024 | Applications of N2–N4 dismissed (para 7) |
| Oct–Dec 2024, Oct 2025 | Hearings (paras 12–18) |
| 2026 | Final order (para 151) |

## 4. How it was caught
- **Trade pattern:** 433 "scrip days" where the group bought just before the big client bought and sold into its order, or the reverse (para 3v).
- **Phone records:** call records and tower locations linked the dealer and the sub-broker (para 53).
- **Seized phone:** chat screenshots on the sub-broker's phone (para 54).
- **Internet records:** a trading terminal of another broker firm was used from the sub-broker's home (paras 41, 59).
- **One photo of a currency note** linked the dealer to a cash handover (para 54).

## 5. The rule broken
- **SEBI Act s. 12A(a), (b), (c), (e):** no fraud or use of non-public information in securities dealing.
- **PFUTP Regs 3(a)–(d), 4(1), 4(2)(q):** front-running is a fraudulent and unfair trade practice (para 142).
- **SEBI Act s. 11C(3):** N6 and N8 gave false statements on oath (paras 135, 143).

## 6. The penalty (para 151)
| Noticee | Ban (total) | Disgorgement* | Penalty |
|---|---|---|---|
| N1 Dealer | 48 months | joint with N2–N4 | ₹25 lakh |
| N2 Sub-broker | 48 months | ₹4.82 lakh | ₹25 lakh |
| N3 N2's wife | 24 months | ₹24.87 lakh | ₹15 lakh |
| N4 N2's HUF | 24 months | ₹31.57 lakh | ₹15 lakh |
| N5 Benzer Dept. Stores | 24 months | ₹46.60 lakh | ₹15 lakh |
| N6 N5's director | 24 months | joint with N5 | ₹16 lakh |
| N7 CHL Stock Concepts | 36 months | ₹21.30 lakh | ₹20 lakh |
| N8 N7's director | 36 months | ₹0.45 lakh | ₹21 lakh |

\*Plus 12% simple interest a year from 31-May-2022. The total disgorgement is ₹1.30 crore, paid from the money already impounded.
N1, N2 and N8 cannot be a director or KMP of a listed company or SEBI intermediary for 2 years (151.3).

## 7. Defences and SEBI's reply
- **"My statement was taken by force"** (N2): rejected. No details were given, and the claim came late (paras 32–38).
- **"The case took 3 years, so I was harmed"** (N3): rejected. It was a complex 14-month investigation (para 27).
- **"We never met the dealer"** (N7/N8): rejected. They shared a terminal and the trades came from the same home (para 104).

## 8. The lesson
- **Retail investors:** a broker who "lends" your account for trades can get you banned too. N3 and N4 got 2 years.
- **Market intermediaries:** your dealer's personal phone is a leak point. Monitor dealer communications.
- **Compliance teams:** front-running shows up as a pattern across many days, not in one trade. Link order logs to employee networks.

## 9. Disclaimer
Educational summary of a public order, not legal advice.

---
### Test result
**Pass, with 1 gap.** The skill followed every rule. The order date was not in the extracted text, and the skill flagged this instead of guessing.
