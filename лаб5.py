import re
import json

def count_html_tags_regex(html_file_path, target_tag):
 
    try:
        with open(html_file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        open_pattern = fr'<{target_tag}(?:\s+[^>]*)?>'
        close_pattern = fr'</{target_tag}>'
        
        open_tags = re.findall(open_pattern, content, re.IGNORECASE)
        close_tags = re.findall(close_pattern, content, re.IGNORECASE)
        
        self_closing_pattern = fr'<{target_tag}(?:\s+[^>]*)?/>'
        self_closing_tags = re.findall(self_closing_pattern, content, re.IGNORECASE)
        
        paired_count = min(len(open_tags), len(close_tags))
        
        result = {
            "file_path": html_file_path,
            "target_tag": target_tag,
            "open_tags_count": len(open_tags),
            "close_tags_count": len(close_tags),
            "self_closing_tags_count": len(self_closing_tags),
            "paired_tags_count": paired_count,
            "unpaired_tags_count": abs(len(open_tags) - len(close_tags))
        }
        
        return paired_count, json.dumps(result, indent=2, ensure_ascii=False)
        
    except Exception as e:
        error_result = {"error": str(e), "file_path": html_file_path}
        return 0, json.dumps(error_result, indent=2, ensure_ascii=False)