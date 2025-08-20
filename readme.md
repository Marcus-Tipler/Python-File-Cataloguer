**WARNING:**
This software was designed with specific criteria in mind, which may not align with your own needs or expectations. It is intended for use in a business context where certain assumptions are made about the data and systems involved. 


**PLEASE BE ADVISED THAT USE OF THIS SOFTWARE MAY BE DESTRUCTIVE AND COULD RESULT IN DATA LOSS OR OTHER UNINTENDED CONSEQUENCES IF NOT USED PROPERLY.**


**DESCRIPTION:**
This program takes a command-line argument of the file path you would like to catalogue. Its primary function is to remove duplicate files and ensure data redundancy, as was the case with the Farm and Campsite near Loch Ness.

```java
python3 cataloguer.py "./unmanaged/"
```
This will automatically catalogue the files based on their filetypes all of which can be modified or added in the source code at will. 
It will be catalogued as follows.
```java
|-./
  |- Documents (PDF Files)/
  |- Images/
  |- Videos/
  |- Notes (TXT, DocX type files)/
  |- Metadata Files (Spreadsheets)/
  |- Miscellaneous Files (All other extensions)/
```
As we were 100% sure that there were no duplicate files from any given machine, all we had to do was override files that had the same title to remove duplicates.
All folders will be placed where the executable Python File lies, so just place the file where you'd like the catalogued files to be placed. Make sure this isn't the same directory that you're trying to sort in the first place as this may cause an infinite loop. This tool can 100% be improved, however it was made to suit one purpose and it has more than served it's purpose.


**BACKGROUND:**
I was approached by this establishment to resolve issues they were experiencing with their data. The problem arose when all laptops at the reception desk were upgraded, and the data was copied from the old machines (including drivers). This resulted in a situation where the new machines had incorrect drivers installed, making them non-functional and unstable, resulting in the company nearly losing all of their 'mission critical' data. I was tasked with installing new, redundant infrastructure to securely store their files.


**SOLUTION:**
To rectify this issue, I created a TrueNAS Server and removed the duplicate files from the bodged copy of the drives. The remaining files were then uploaded to the on-premise data storage solution, ensuring redundancy for their mission-critical files. Additionally, I implemented pattern detection and manual oversight to eliminate duplicates and ensure data integrity.


**FUNCTIONALITY:**
This program utilises a command-line interface to:
1. Remove duplicate files based on manual overlooking and pattern detection.
2. Ensure data redundancy by uploading the remaining files to an on-premise storage solution (TrueNAS Server).


**DISCLAIMER:**
The author and creators of this software disclaim any liability for damages or losses resulting from the use of this program. Use at your own risk.


**COPYRIGHT NOTICE:**
This software is Open Source but any credits given are appreciated for your personal use.