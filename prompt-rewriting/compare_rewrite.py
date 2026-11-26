
import json
from pathlib import Path

from pipeline import rewrite_prompt, generate_image_gpt_image
from main import REQUIREMENTS

output_dir = Path("outputs/rewrite_comparison")
output_dir.mkdir(parents=True, exist_ok=True)

test_ids = ["headphone-poster", "agi-programmer"]

for item in REQUIREMENTS:
    if item["id"] not in test_ids:
        continue

    requirement = item["text"]

    print("\n" + "=" * 60)
    print("原始需求:", requirement)

    # 节点1：Kimi 改写提示词
    rewrite, rewrite_record = rewrite_prompt(requirement)

    print("\nPrompt:")
    print(rewrite["prompt"])

    print("\nNegative Prompt:")
    print(rewrite["negative_prompt"])

    print("\nStyle Notes:")
    print(rewrite["style_notes"])

    # 将改写结果转换成 GPT-Image 的文本输入
    rewritten_prompt = (
        rewrite["prompt"]
        + "\nAvoid: "
        + rewrite["negative_prompt"]
    )

    # 节点2：GPT-Image 2 生成图片
    image_bytes, mime, image_record = (
        generate_image_gpt_image(rewritten_prompt)
    )

    image_path = output_dir / f"{item['id']}_rewritten.png"
    image_path.write_bytes(image_bytes)

    # 保存实验记录
    evidence = {
        "original_prompt": requirement,
        "rewrite": rewrite,
        "image_prompt": rewritten_prompt,
        "rewrite_call": rewrite_record,
        "image_call": image_record,
    }

    json_path = output_dir / f"{item['id']}_evidence.json"
    json_path.write_text(
        json.dumps(evidence, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("\n图片已保存:", image_path)
