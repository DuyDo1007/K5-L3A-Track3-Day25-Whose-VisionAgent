from PIL import Image


def test_consistency_with_validator(monkeypatch):
    from lab25 import pipeline

    def validate(box):
        if box is None:
            return ["missing"]
        x1, y1, x2, y2 = box
        return [] if 0 <= x1 < x2 <= 1000 and 0 <= y1 < y2 <= 1000 and 0.002 < (x2 - x1) * (y2 - y1) / 1_000_000 < 0.9 else ["invalid"]

    monkeypatch.setattr(pipeline, "box_errors", validate)
    valid = pipeline.enforce_consistency({"decision": "approve", "rationale": "dent"}, [100.1, 100, 500, 500])
    assert valid["decision"] == "APPROVE" and valid["box_norm1000"] == [100, 100, 500, 500]
    assert valid["abstain_reason"] is None and valid["consistency_fix"] is None
    for fields, box in (({"decision": "unknown"}, [100, 100, 500, 500]),
                        ({"decision": "REJECT"}, None),
                        ({"decision": "APPROVE"}, [0, 0, 1000, 1000]),
                        ({"decision": "APPROVE"}, [0, 0, 2.49, 999])):
        result = pipeline.enforce_consistency(fields, box)
        assert result["decision"] == "ABSTAIN" and result["abstain_reason"] == "MISSING_EVIDENCE"
        assert result["box_norm1000"] is None and result["consistency_fix"]
    result = pipeline.enforce_consistency({"abstain": True, "abstain_reason": "blur"}, [100, 100, 500, 500])
    assert result["decision"] == "ABSTAIN" and result["abstain_reason"] == "BLURRY"
    assert result["box_norm1000"] is None and result["consistency_fix"]


def test_overlay_without_boxes(tmp_path):
    from lab25.overlay import draw_overlay

    src = tmp_path / "source.png"
    Image.new("RGB", (100, 80), "white").save(src)
    output = draw_overlay(src, None, None, tmp_path / "nested" / "overlay.png")
    with Image.open(output) as image:
        assert image.size == (100, 80) and image.getpixel((50, 40)) == (255, 255, 255)
