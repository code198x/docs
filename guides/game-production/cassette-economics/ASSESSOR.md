# Cassette economics pilot · assessor key

Use the [learner worksheet](README.md) on paper or give the learner an editable copy. This is an optional Craft activity for practising multiplication, division and reasoning about incomplete sources. Allow a calculator. Ask the learner to explain one result before sharing the key.

## Check the evidence first

- **£1.99** is a period listing: the price printed with *Amstrad Action*’s review of the Amstrad CPC cassette. It does not establish the price paid on each sale or what the publisher received. [*Amstrad Action* no. 18, March 1987, p. 54](https://archive.org/download/Amstrad_Action_Issue_018/Amstrad_Action_Issue_018.pdf#page=54)
- **10p**, **£2,000** and **£10,000** come from the developers’ retrospective. £10,000 is their recollection of a royalty estimate given during the deal, rather than a cash payment made at signing. No exact sales count, signed recoupment clause or allocation of the shop price follows from their account. [Oliver Twins, *Super Robin Hood*](https://www.olivertwins.com/games/super-robin-hood#making-the-game)
- Use the [Vault’s Budget Games entry](https://code198x.com/vault/distribution/budget-games/) to discuss distributors, retailers and physical production. Its separate £6.95 example does not establish a split for *Super Robin Hood*.

## Model results

Multiply qualifying copies by £0.10 for royalties earned. Deal A pays the excess above £2,000, or zero if the amount earned is smaller. Deal B pays all royalties earned. Add the already-paid advance once to the relevant further-payment figure for the developer’s total cash once all amounts due are paid.

| Qualifying copies | Royalties earned | Deal A · further cash | Deal B · further cash |
| ---: | ---: | ---: | ---: |
| 10,000 | £1,000 | £0 | £1,000 |
| 20,000 | £2,000 | £0 | £2,000 |
| 50,000 | £5,000 | £3,000 | £5,000 |

At 10,000 copies the totals are £2,000 in deal A and £3,000 in deal B. Exactly 20,000 copies exhaust the advance in deal A. The next copy triggers 10p in further royalties. At 100,000 copies, the model earns £10,000 in royalties. The copy counts are arithmetic results and cannot establish actual sales.

The royalty threshold tells us when the developer earns a further payment under deal A. Publisher break-even depends on the publisher’s own receipts and costs, such as how much of a sale it receives after channel deductions and what it pays to manufacture and distribute the stock. Scheduled payment dates and returns can affect cash flow. No publisher margin or profit can be calculated from the supplied facts.

## Optional digital model

Enter `10` in `B1` for royalty pence per copy and `200000` in `C1` for advance pence. Label these cells. Use the columns below in a spreadsheet or calculate the same values by hand. Keep the arithmetic in whole pence and divide by 100 for pounds.

| Column | Heading | Row 4 example |
| --- | --- | --- |
| A | Qualifying copies | `10000` |
| B | Royalties earned | `=A4*$B$1` |
| C | Deal A further cash | `=MAX(0,B4-$C$1)` |
| D | Deal B further cash | `=B4` |
| E | Deal A total cash | `=$C$1+C4` |
| F | Deal B total cash | `=$C$1+D4` |

Fill the formulas down for 20,000 and 50,000 copies. As a check, at 19,999, 20,000 and 20,001 copies deal A’s further cash should be 0p, 0p and 10p.

## Check understanding

Ask the learner to classify the figures as a period listing, a creator recollection, or a model input or result. Then change one assumption, such as doubling the royalty rate, and ask them to predict and check the first copy count that triggers a further payment. At 20p it is 10,001 copies. Look for an explanation of why the result changes and why it still says nothing about publisher break-even.

Record any confusion about money already paid versus money newly due, or about using list price as publisher revenue. This draft contains an arithmetic check and an assessment prompt. A learner trial is still pending. [Planning issue and pilot proposal](https://github.com/code198x/docs/issues/278#issuecomment-7122693120)
