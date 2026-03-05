from pathlib import Path
from src.aws.s3 import list_keys, uploading_file,delete_key,creating_bucket
import argparse
import logging

_dic_file_2_key:dict[str,str] = {}
_prefix = "llm_chat/"

def check_if_file_exist_s3(file_path:Path):
    global _dic_file_2_key
    global _prefix
    key = _dic_file_2_key.get(str(file_path))
    keys = list_keys(_prefix)
    if not key:
        raise ValueError("Not such a file")
    if key in keys:
        # file exist locally and on s3, take action
        # TODO make it sync
        pass
    else:
        # exist locally
        key = _dic_file_2_key.get(str(file_path))
        uploading_file(file_path=file_path,key=key)
        pass

    pass

def process_doc():
    prompt_root_path = Path.cwd() / "src/features/llm_chat/prompts"
    file_pathes = [p for p in prompt_root_path.rglob("*.txt")]
    for path in file_pathes:
        check_if_file_exist_s3(path)
    pass

def seed_database():
    global _dic_file_2_key
    prompt_root_path = Path.cwd() / "src/features/llm_chat/prompts"
    file_pathes = [p for p in prompt_root_path.rglob("*.txt")]
    for path in file_pathes:
        key = generate_new_s3_key(file_path=path)
        _dic_file_2_key[str(path)] = key


def clean_s3_bukcet():
    global _dic_file_2_key
    global _prefix
    keys = list_keys(_prefix)
    values = _dic_file_2_key.values()
    for key in keys:
        if key in values:
            continue
        delete_key(key)

    pass
def generate_new_s3_key(file_path:Path)->str:
    key = " llm_chat" + file_path.name + file_path.suffix
    return key
def main(feature_name: str):
    seed_database()
    creating_bucket()
    clean_s3_bukcet()
    process_doc()


if __name__ == "__main__":
    argparse = argparse.ArgumentParser(description="LLM Chat Client")
    argparse.add_argument(
        "message",
        type=str,
        help="The message to send to the LLM chat client",
    )
    args = argparse.parse_args()
    message = args.message
    # logger.info(f"Sending message to LLM chat client: {message}")
    response = main(message)
