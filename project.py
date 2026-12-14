import sys
import difflib
import re
from datetime import date
from pathlib import Path
import csv

# must have a main function and three or more additional functions at the level of main, testable via pytest
# Any pip-installable libraries that your project requires must be listed, one per line,
# in a file called requirements.txt in the root of your project.

def main():
    total_args = len(sys.argv)
    try:
        # only accepts 2 arguments: the name of the file and the name of a valid vault
        if total_args == 2 and Path(sys.argv[1]).is_dir():
            vault = Path(sys.argv[1])
            folders, files = check_vault(vault)
            folders_needing_attention = check_folder_naming(folders)
            files_needing_attention = check_file_naming(files)
            dupes_identified = check_duplicate_files(files)

            # convert lists to dicts
            folders_headers = ["folder_name", "description"]
            folder_dict_list = [dict(zip(folders_headers, item)) for item in folders_needing_attention]
            files_headers = ["file_name", "description"]
            files_dict_list = [dict(zip(files_headers, item)) for item in files_needing_attention]
            dupe_headers = ["file_name_a", "file_name_b", "dupe_score"]
            dupe_dict_list = [dict(zip(dupe_headers, item)) for item in dupes_identified]

            datasets = [
                ("folders_to_review.csv", folders_headers, folder_dict_list),
                ("files_to_review.csv", files_headers, files_dict_list),
                ("files_might_be_dupes.csv", dupe_headers, dupe_dict_list),
            ]

            for filename, fields, rows in datasets:
                with open(filename, mode="w", newline="", encoding="utf-8") as csvfile:
                    writer = csv.DictWriter(csvfile, fieldnames=fields)
                    writer.writeheader()
                    writer.writerows(rows)

        elif total_args < 2:
            sys.exit("Too few command-line arguments.")
        elif total_args > 2:
            sys.exit("Too many command-line arguments.")
        else:
            sys.exit("Vault folder not found.")
    except ValueError:
        sys.exit("Please provide valid command-line arguments.")


def check_vault(vault):
    #use pathlib to traverse folder structure
    folders, files = [], []
    for item in vault.rglob("*"):
        if item.is_dir():
            folders.append(item)
        if item.suffix == ".md":
           files.append(item)

    return folders, files


def check_folder_naming(folders):
    #use file.stem and re
    folders_needing_attention = []
    yy_mm = date.today().strftime('%Y-%m')
    yyyy, mm = map(int, yy_mm.split("-"))


    for folder in folders:
        #check YY-MM naming convention and check date
        last_six_chars = folder.stem[-6:]
        if re.search(r"_[2][6]_[0-1][0-9]", last_six_chars):
            convert_dashes = last_six_chars.replace("_", "-")
            remove_leading_dash = convert_dashes[-5:]
            convert_year_yyyy = f"20{remove_leading_dash}"

            #check to see if named date is equal to or greater than 6 months before today
            folder_year, folder_month = map(int, convert_year_yyyy.split("-"))
            convert_folder_to_months = (folder_year * 12 + folder_month)
            convert_today_to_months_sub_six = (yyyy * 12 + mm) - 6
            if convert_folder_to_months < convert_today_to_months_sub_six:
                message = "Needs review: Folder date older than 6 months"
                folder_and_message = [folder.stem, message]
                folders_needing_attention.append(folder_and_message)

        else:
            message = "Needs review: Folder does not follow naming convention or is very outdated"
            folder_and_message = (folder.stem, message)
            folders_needing_attention.append(folder_and_message)

    return folders_needing_attention



def check_file_naming(files):
    #use file.stem and re
    #check YY-MM naming convention  ALSO, check .md extension
    files_needing_attention = []
    for file in files:
        first_ten_chars = file.stem[0:11]
        if not re.search(r"([2][0][2][6])*_[0-1][0-9]_[0-3][0-9]", first_ten_chars) and file.suffix == (".md"):
            message = "Needs review: File does not follow naming convention"
            file_and_message = (file.stem, message)
            files_needing_attention.append(file_and_message)

    return files_needing_attention


def check_duplicate_files(files, threshold=0.75):
    #use difflib to compare contents in file
    dupes_identified = []

    for i in range(len(files)):
        for j in range(i + 1, len(files)):
            file_a = files[i]
            file_b = files[j]

            words_a = file_a.read_text(encoding="utf-8").lower().split()
            words_b = file_b.read_text(encoding="utf-8").lower().split()

            score = difflib.SequenceMatcher(None, words_a, words_b).ratio()

            if score >= threshold:
                dupes_identified.append((file_a.stem, file_b.stem, round(score, 2)))

    return dupes_identified


if __name__ == "__main__":
    main()
