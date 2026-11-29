
# Poultry Farm Data Dictionary

## Project Overview
This project analyzes broiler poultry farm performance.

## Daily Farm Data

| Column | Meaning |
|---|---|
| Date | Date of observation |
| Batch_ID | Unique batch identification |
| Opening_Birds | Birds alive at the start of the day |
| Daily_Mortality | Birds that died during the day |
| Feed_Consumed_Kg | Feed consumed in kilograms |
| Water_Consumed_L | Water consumed in litres |
| Notes | Additional farm observations |

## Batch Details

| Column | Meaning |
|---|---|
| Batch_ID | Unique batch identification |
| Placement_Date | Date chicks arrived |
| Initial_Birds | Number of chicks placed |
| Company | Contract farming company |
| Target_Days | Planned growing period |

## Weight and Sale Data

| Column | Meaning |
|---|---|
| Date | Weighing or sale date |
| Batch_ID | Related batch |
| Birds_Sold | Number of birds sold |
| Avg_Weight_Kg | Average bird weight in kilograms |
| Total_Weight_Kg | Total live weight sold |

## Settlement Data

| Column | Meaning |
|---|---|
| Batch_ID | Related batch |
| Growing_Charges | Payment for growing birds |
| Deductions | Amount deducted |
| Final_Payment | Final amount paid to the farm |

## Data Quality Rules
- Keep original data unchanged.
- Distinguish daily mortality from cumulative mortality.
- Verify settlement figures against company records.
- Do not assume company-provided feed and medicines are farm expenses.
- Clearly label sample data and actual farm data.
