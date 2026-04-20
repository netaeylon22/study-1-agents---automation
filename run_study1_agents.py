import json
import os
import time
from pathlib import Path

import requests

COMFY_URL = "http://127.0.0.1:8188"

# Where to save the videos on your Mac
LOCAL_BASE_DIR = Path.home() / "Downloads" / "study 1 agents"

# API workflow file
WORKFLOW_API_PATH = "Neta study 1 api.json"

# Characters
CHARACTERS = [
    {
        "name": "S097",
        "start_image": "S097_006_00000001.png",
        "end_image": "S097_006_00000005.png",
    },
    {
        "name": "S105",
        "start_image": "S105_004_00000001.png",
        "end_image": "S105_004_00000026.png",
    },
    {
        "name": "S114",
        "start_image": "S114_002_00000001.png",
        "end_image": "S114_002_00000016.png",
    },
    {
        "name": "S115",
        "start_image": "S115_005_00000001.png",
        "end_image": "S115_005_00000015.png",
    },
    {
        "name": "S118",
        "start_image": "S118_002_00000001.png",
        "end_image": "S118_002_00000012.png",
    },
    {
        "name": "S124",
        "start_image": "S124_007_00000001.png",
        "end_image": "S124_007_00000010.png",
    },
    {
        "name": "S125",
        "start_image": "S125_005_00000001.png",
        "end_image": "S125_005_00000007.png",
    },
    {
        "name": "S129",
        "start_image": "S129_012_00000001.png",
        "end_image": "S129_012_00000011.png",
    },
    {
        "name": "S132",
        "start_image": "S132_007_00000001.png",
        "end_image": "S132_007_00000019.png",
    },
    {
        "name": "S133",
        "start_image": "S133_010_00000001.png",
        "end_image": "S133_010_00000010.png",
    },
    {
        "name": "S50",
        "start_image": "S050_006_00000001.png",
        "end_image": "S050_006_00000012.png",
    },
    {
        "name": "S77",
        "start_image": "S077_002_00000001.png",
        "end_image": "S077_002_00000018.png",
    },
]

# 12 videos for each character
JOBS = [
    # 1s
    {
        "label": "1s_Linear",
        "params": {
            "method": "linear",
            "n_points": 30,
            "easing_function": "Linear",
            "segment_mode": "uniform",
            "split_point": 0.5,
            "compressed_segment": "second",
            "compression_ratio": 1.0,
        },
    },
    {
        "label": "1s_Log",
        "params": {
            "method": "linear",
            "n_points": 30,
            "easing_function": "Log",
            "segment_mode": "two_phase_cut",
            "split_point": 0.5,
            "compressed_segment": "second",
            "compression_ratio": 1.0,
        },
    },
    {
        "label": "1s_Exp",
        "params": {
            "method": "linear",
            "n_points": 30,
            "easing_function": "Exp",
            "segment_mode": "two_phase_cut",
            "split_point": 0.5,
            "compressed_segment": "first",
            "compression_ratio": 1.0,
        },
    },

    # 2s
    {
        "label": "2s_Linear",
        "params": {
            "method": "linear",
            "n_points": 60,
            "easing_function": "Linear",
            "segment_mode": "uniform",
            "split_point": 0.5,
            "compressed_segment": "second",
            "compression_ratio": 1.0,
        },
    },
    {
        "label": "2s_Log",
        "params": {
            "method": "linear",
            "n_points": 60,
            "easing_function": "Log",
            "segment_mode": "two_phase_cut",
            "split_point": 0.5,
            "compressed_segment": "second",
            "compression_ratio": 0.5,
        },
    },
    {
        "label": "2s_Exp",
        "params": {
            "method": "linear",
            "n_points": 60,
            "easing_function": "Exp",
            "segment_mode": "two_phase_cut",
            "split_point": 0.5,
            "compressed_segment": "first",
            "compression_ratio": 0.5,
        },
    },

    # 3s
    {
        "label": "3s_Linear",
        "params": {
            "method": "linear",
            "n_points": 90,
            "easing_function": "Linear",
            "segment_mode": "uniform",
            "split_point": 0.5,
            "compressed_segment": "second",
            "compression_ratio": 1.0,
        },
    },
    {
        "label": "3s_Log",
        "params": {
            "method": "linear",
            "n_points": 90,
            "easing_function": "Log",
            "segment_mode": "two_phase_cut",
            "split_point": 0.5,
            "compressed_segment": "second",
            "compression_ratio": 0.3333333333,
        },
    },
    {
        "label": "3s_Exp",
        "params": {
            "method": "linear",
            "n_points": 90,
            "easing_function": "Exp",
            "segment_mode": "two_phase_cut",
            "split_point": 0.5,
            "compressed_segment": "first",
            "compression_ratio": 0.3333333333,
        },
    },

    # 4s
    {
        "label": "4s_Linear",
        "params": {
            "method": "linear",
            "n_points": 120,
            "easing_function": "Linear",
            "segment_mode": "uniform",
            "split_point": 0.5,
            "compressed_segment": "second",
            "compression_ratio": 1.0,
        },
    },
    {
        "label": "4s_Log",
        "params": {
            "method": "linear",
            "n_points": 120,
            "easing_function": "Log",
            "segment_mode": "two_phase_cut",
            "split_point": 0.5,
            "compressed_segment": "second",
            "compression_ratio": 0.25,
        },
    },
    {
        "label": "4s_Exp",
        "params": {
            "method": "linear",
            "n_points": 120,
            "easing_function": "Exp",
            "segment_mode": "two_phase_cut",
            "split_point": 0.5,
            "compressed_segment": "first",
            "compression_ratio": 0.25,
        },
    },
]

def build_smart_name(params: dict) -> str:
    easing = params["easing_function"]
    n_points = int(params["n_points"])

    full_seconds = n_points / 30.0
    half_seconds = (n_points / 2) / 30.0

    full_seconds_str = f"{full_seconds:.1f}"
    half_seconds_str = f"{half_seconds:.1f}"

    if easing == "Log":
        return f"Log_{half_seconds_str}a"
    elif easing == "Exp":
        return f"Exp_{half_seconds_str}b"
    elif easing == "Linear":
        return f"Linear_{full_seconds_str}"
    else:
        return f"{easing}_{full_seconds_str}"

def load_workflow_api(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def queue_prompt(prompt: dict) -> str:
    response = requests.post(f"{COMFY_URL}/prompt", json={"prompt": prompt}, timeout=60)
    response.raise_for_status()
    data = response.json()
    return data["prompt_id"]


def get_history(prompt_id: str) -> dict:
    response = requests.get(f"{COMFY_URL}/history/{prompt_id}", timeout=60)
    response.raise_for_status()
    return response.json()


def wait_for_completion(prompt_id: str, poll_seconds: float = 1.5, timeout_seconds: int = 7200) -> dict:
    start = time.time()

    while True:
        if time.time() - start > timeout_seconds:
            raise TimeoutError(f"Timed out waiting for prompt_id={prompt_id}")

        history = get_history(prompt_id)

        if prompt_id in history:
            prompt_result = history[prompt_id]

            # Check if ComfyUI returned an error
            if "status" in prompt_result:
                status = prompt_result["status"]
                if isinstance(status, dict) and status.get("status_str") == "error":
                    raise RuntimeError(f"ComfyUI reported an error for prompt_id={prompt_id}: {status}")

            return prompt_result

        time.sleep(poll_seconds)


def extract_video_file_info(prompt_result: dict) -> dict:
    """
    מנסה למצוא את קובץ הווידאו מתוך ה-history.
    """
    outputs = prompt_result.get("outputs", {})
    if not outputs:
        raise ValueError("No outputs found in prompt result")

    for node_id, node_output in outputs.items():
        gifs = node_output.get("gifs")
        if gifs and len(gifs) > 0:
            return gifs[0]

        images = node_output.get("images")
        if images and len(images) > 0:
            # fallback
            return images[0]

    raise ValueError("Could not find downloadable video info in outputs")


def download_output_file(file_info: dict, save_path: Path) -> None:
    filename = file_info["filename"]
    subfolder = file_info.get("subfolder", "")
    file_type = file_info.get("type", "output")

    params = {
        "filename": filename,
        "subfolder": subfolder,
        "type": file_type,
    }

    response = requests.get(f"{COMFY_URL}/view", params=params, timeout=300)
    response.raise_for_status()

    save_path.parent.mkdir(parents=True, exist_ok=True)
    with open(save_path, "wb") as f:
        f.write(response.content)


def build_prompt(base_workflow: dict, character: dict, job: dict) -> tuple[dict, str]:
    workflow = json.loads(json.dumps(base_workflow))  # deep copy

    # LoadImage start/end
    workflow["23"]["inputs"]["image"] = character["start_image"]
    workflow["25"]["inputs"]["image"] = character["end_image"]

    # Param iterator: config אחד בלבד + index=0
    workflow["125"]["inputs"]["params_json"] = json.dumps([job["params"]], ensure_ascii=False, indent=2)
    workflow["125"]["inputs"]["index"] = 0

    # שם קובץ ישיר ל-VideoCombine
    smart_name = build_smart_name(job["params"])
    filename_prefix = f"{character['name']}/{smart_name}"
    workflow["27"]["inputs"]["filename_prefix"] = filename_prefix

    return workflow, filename_prefix


def main():
    LOCAL_BASE_DIR.mkdir(parents=True, exist_ok=True)

    base_workflow = load_workflow_api(WORKFLOW_API_PATH)

    total_runs = len(CHARACTERS) * len(JOBS)
    run_counter = 0

    print(f"Starting study 1 batch: {total_runs} videos total")
    print(f"Local save dir: {LOCAL_BASE_DIR}")

    for character in CHARACTERS:
        character_dir = LOCAL_BASE_DIR / character["name"]
        character_dir.mkdir(parents=True, exist_ok=True)

        for job in JOBS:
            run_counter += 1
            print(f"\n[{run_counter}/{total_runs}] {character['name']} -> {job['label']}")

            prompt, filename_prefix = build_prompt(base_workflow, character, job)

            prompt_id = queue_prompt(prompt)
            print(f"Queued prompt_id={prompt_id}")

            result = wait_for_completion(prompt_id)
            print("Generation finished")

            file_info = extract_video_file_info(result)

            # Save the file locally with the smart file name
            extension = Path(file_info["filename"]).suffix or ".mp4"
            smart_name = build_smart_name(job["params"])
            local_save_path = character_dir / f"{smart_name}{extension}"

            download_output_file(file_info, local_save_path)
            print(f"Saved locally: {local_save_path}")

    print("\nDONE - all videos were downloaded to your Downloads folder.")


if __name__ == "__main__":
    main()