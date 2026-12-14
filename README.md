 # Local Obsidian Vault Reviewer
    #### Video Demo:  https://youtu.be/2u77vOIIXxs
    #### Description:
    Some folks like using Obsidian to organize their notes and connect those notes via MCP to various services.
    This allows for the centralization of one's knowledge base and notes that can be accessed across different services,
    and helps maintain ownership by keeping local files in "vault" or directory. I use this to specifically save outputs
    I might want from AI in the future, or to ensure I've included content I want a service to access, that I can then
    easily store, access, and modify on my computer as I wish. I have a set naming convention for folders and files. For folders, the naming
    convention is "topic_of_the_folder_YY_MM" so I can easily reference the most recent notes on a given topic.
    In the folders, the file naming convention is "YYYY_MM_DD_topic_of_the_note.md". This helps me when I search across notes
    in my vault and find information I'm looking for, as I can easily reference when the note was added.

    It would be helpful, on occassion, to easily run a command to identify potentially outdated folders and files and potential
    duplicate files across folders. The Local Obsidian Vault Reviewer does just that: checking the naming convention, then the date
    of folders, returning what does not meet convention or is older than 6 months. It also reviews files for naming convention and ones
    that contain duplicative information.

    The Local Obisidian Vault Reviewer takes one command-line argument, in the case of this example: obsidian_vault
    The obsidian_vault is providied, along with 4 example folders, and in those folders, an example file.

    The project first iterates and makes a copy of each folder and each file in the vault via check_vault(). Then, the
    folder naming is and date range is verified using check_folder_naming(). If a folder does not follow the naming
    convention of six characters, including _YY_MM or the creation of the folder is greater than 6 months from today's date
    (November 29, 2026 at the time of creating this), the folder is added to a list that gets returned for review.

    The project then uses check_file_naming() to verify if the files are matching the naming convention of "YYYY-MM-DD". There
    is no need to check the date here, as in theory, only notes created in the month of it's parent folder would exist here, and
    the month is checked in the check_folder_naming() function. Both check_folder_naming() and check_file_naming() use regex to search
    the file.stem, utilizing pathlib. And then date is used, along with some basic math, to determine if the folder is older than 6 months.
    If a file is found to not match the naming convention, it will be returned in a list.

    The project then uses check_duplicate_files() to check each file against every other file using difflib sequence matcher to detect matching strings of text and create a ratio of similarity. I set the threshold for flagging similiarty to .70 on a 0 - 1 scale. If two files are
    found to meet or exceed the threshhold, both files names and the score are returned in a list.

    Finally, the main function takes all three of the returned lists and converts them into dicts, then using DictWriter outputs 3
    separate csv files, folders_to_review.csv, files_to_review.csv, and files_might_be_dupes.csv.

    RUNNING python project.py obsidian_vault

    If you run the correct command, the output should be the 3 csv files mentioned above, each containing some data.

    For folders_to_review.csv:
      folder_name,description
      harry_potter_25_10,Needs review: Folder does not follow naming convention or is very outdated
      harry_potter_26_04,Needs review: Folder date older than 6 months
      does_not_follow_naming_convention,Needs review: Folder does not follow naming convention or is very outdated

   For files_to_review.csv:
      file_name,description
      25_10_houses,Needs review: File does not follow naming convention
      sample,Needs review: File does not follow naming convention

   For files_might_be_dupes:
      file_name_a,file_name_b,dupe_score
      25_10_houses,2026_04_16_key_info,0.77

   In the event you do not type the correct command, the system will exit and let you know why.

   There are no libarries to install.
