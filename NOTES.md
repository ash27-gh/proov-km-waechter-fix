# What I checked, and what the agent got wrong

## What the agent got wrong

While checking the project, I found that the wear calculation was using `//` instead of `/`. Because of this, the wear percentage was showing incorrect results.

I also noticed that when a car had no last service reading, the program treated it as zero. This could give a wrong result.

During the data analysis, I also noticed that the agent made a mistake when explaining how many cars in the top 10 had crossed the 80% service limit. I checked the values and found that the correct number was eight, not five.

## What I checked before I accepted its work

I checked whether the wear calculation was corrected and whether missing service readings were handled properly.

I also checked that the 80% service rule was not changed.

I ran the test cases and the `verify.py` file to check the changes. The tests passed, and the final verification showed 10 out of 11 checks passing. The remaining check was for this NOTES.md file.

## What the data actually said

From the data analysis, I found that the main factors related to breakdowns were:

- Kilometres travelled since the last service.
- Average kilometres driven per day.
- Vehicle load factor.

I was surprised that total odometer reading and vehicle age had almost no relationship with breakdowns in this dataset.

The analysis also showed that cars which broke down had a higher average risk score (61.5) than healthy cars (41.3).

From this project, I learned that AI-generated code and results should always be checked before accepting them.