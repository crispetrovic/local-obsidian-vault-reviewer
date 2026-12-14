import pytest
from project import check_vault, check_folder_naming, check_file_naming, check_duplicate_files
from pathlib import Path

CURRENT_DIR = Path(__file__).parent

def test_check_vault_real_folders():
    obsidian_vault = CURRENT_DIR / "obsidian_vault"
    expected_folders = {obsidian_vault/"does_not_follow_naming_convention", obsidian_vault/"harry_potter_25_10", obsidian_vault/"harry_potter_26_04", obsidian_vault/"learn_python_26_11"}
    folders, files = check_vault(obsidian_vault)
    assert expected_folders.issubset(folders)


def test_check_vault_real_files():
    obsidian_vault = CURRENT_DIR / "obsidian_vault"
    expected_files = {obsidian_vault/"does_not_follow_naming_convention"/"sample.md", obsidian_vault/"harry_potter_25_10"/"25_10_houses.md", obsidian_vault/"harry_potter_26_04"/"2026_04_16_key_info.md", obsidian_vault/"learn_python_26_11"/"2026_11_08_list_vs_dict.md"}
    folders, files = check_vault(obsidian_vault)
    assert expected_files.issubset(files)

def test_check_folder_naming():
    obsidian_vault = CURRENT_DIR / "obsidian_vault"
    expected_folders = {"does_not_follow_naming_convention", "harry_potter_25_10", "harry_potter_26_04"}
    folders, files = check_vault(obsidian_vault)
    folders_needing_attention = check_folder_naming(folders)
    for folders in folders_needing_attention:
        folder = folders[0]
        assert folder in expected_folders

def test_check_folder_naming_inccorect():
    obsidian_vault = CURRENT_DIR / "obsidian_vault"
    expected_folders = {"learn_python_26_11"}
    folders, files = check_vault(obsidian_vault)
    folders_needing_attention = check_folder_naming(folders)
    for folders in folders_needing_attention:
        folder = folders[0]
        assert folder not in expected_folders

def test_check_file_naming_correct():
    obsidian_vault = CURRENT_DIR / "obsidian_vault"
    expected_files = {"sample", "25_10_houses"}
    folders, files = check_vault(obsidian_vault)
    files_needing_attention = check_file_naming(files)
    for files in files_needing_attention:
        file = files[0]
        assert file in expected_files

def test_check_file_naming_incorrect():
    obsidian_vault = CURRENT_DIR / "obsidian_vault"
    expected_files = {"2026_04_16_key_info", "2026_11_08_list_vs_dict"}
    folders, files = check_vault(obsidian_vault)
    files_needing_attention = check_file_naming(files)
    for files in files_needing_attention:
        file = files[0]
        assert file not in expected_files


def test_check_duplicate_files():
    obsidian_vault = CURRENT_DIR / "obsidian_vault"
    expected_files = {"2026_04_16_key_info", "25_10_houses"}
    folders, files = check_vault(obsidian_vault)
    possible_dupes = check_duplicate_files(files)
    for files in possible_dupes:
        file = files[0]
        assert file in expected_files


def test_check_duplicate_files_incorrect():
    obsidian_vault = CURRENT_DIR / "obsidian_vault"
    expected_files = {"sample", "2026_11_08_list_vs_dict"}
    folders, files = check_vault(obsidian_vault)
    possible_dupes = check_duplicate_files(files)
    for files in possible_dupes:
        file = files[0]
        assert file not in expected_files
