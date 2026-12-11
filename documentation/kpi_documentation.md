# Financial Inclusion Analytics – KPI Definitions

## 1. Portfolio at Risk 30 (PAR30)
Percentage of outstanding loan principal associated with loans overdue by more than 30 days.

Formula:
PAR30 = (Outstanding principal of loans with DPD > 30 / Total outstanding principal) × 100

## 2. Portfolio at Risk 90 (PAR90)
Percentage of outstanding loan principal associated with loans overdue by more than 90 days.

Formula:
PAR90 = (Outstanding principal of loans with DPD > 90 / Total outstanding principal) × 100

## 3. Collection Efficiency
Percentage of scheduled repayment amounts collected.

Formula:
Collection Efficiency = (Amount collected / Scheduled amount due) × 100

Implementation note:
Calculated using amount_paid recorded against reporting-month snapshots divided by amount_due. This is a snapshot-based proxy; it does not independently allocate individual repayments to the oldest outstanding instalments.

## 4. Repayment Vintage
Measures cumulative principal repayment performance by loan disbursement cohort and month-on-book (MOB).

Formula:
Cumulative Repayment % = ((Original cohort principal - Outstanding principal) / Original cohort principal) × 100

Implementation note:
Uses original cohort principal counted once per loan and calendar-month MOB. Outstanding principal is used to estimate cumulative principal repaid.

## 5. Digital Collection Share by Value
Percentage of total repayment value received through digital channels.

Digital channels: UPI, Debit Card, Bank Transfer.

Formula:
Digital Value Share = (Digital collection value / Total collection value) × 100

## 6. Digital Collection Share by Transaction Count
Percentage of repayment transactions received through digital channels.

Formula:
Digital Transaction Share = (Digital transaction count / Total transaction count) × 100

## 7. Month-on-Month (MoM) Change
Change in digital collection share compared with the previous month.

Formula:
MoM Change (pp) = Current month digital share - Previous month digital share

MoM Growth % = ((Current share - Previous share) / Previous share) × 100

## 8. Year-on-Year (YoY) Change
Change in digital collection share compared with the same month in the previous year.

Formula:
YoY Change (pp) = Current month digital share - Previous year's digital share

YoY Growth % = ((Current share - Previous year's share) / Previous year's share) × 100

## 9. Average Payment by Channel
Average repayment transaction amount for each payment channel.

Formula:
Average Payment = Total collection value for channel / Number of transactions for channel

All monetary values are expressed in Indian Rupees (INR).