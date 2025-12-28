import xml.etree.ElementTree as ET
import os
import pyperclip
import time

# 书籍缩写映射
book_info = {
    "1": {"en_sim": "Gen", "zh_sim": "创", "gr_sim": "Γεν", "he_sim": "בראשית"},
    "2": {"en_sim": "Ex", "zh_sim": "出", "gr_sim": "Εξ", "he_sim": "שמות"},
    "3": {"en_sim": "Lev", "zh_sim": "利", "gr_sim": "Λευ", "he_sim": "ויקרא"},
    "4": {"en_sim": "Num", "zh_sim": "民", "gr_sim": "Αρ", "he_sim": "במדבר"},
    "5": {"en_sim": "Deut", "zh_sim": "申", "gr_sim": "Δευτ", "he_sim": "דברים"},
    "6": {"en_sim": "Josh", "zh_sim": "书", "gr_sim": "Ιησ", "he_sim": "יהושע"},
    "7": {"en_sim": "Judg", "zh_sim": "士", "gr_sim": "Κριτ", "he_sim": "שופטים"},
    "8": {"en_sim": "Ruth", "zh_sim": "得", "gr_sim": "Ρουθ", "he_sim": "רות"},
    "9": {"en_sim": "1 Sam", "zh_sim": "撒上", "gr_sim": "Α' Σαμ", "he_sim": "שמואל א"},
    "10": {"en_sim": "2 Sam", "zh_sim": "撒下", "gr_sim": "Β' Σαμ", "he_sim": "שמואל ב"},
    "11": {"en_sim": "1 Kgs", "zh_sim": "王上", "gr_sim": "Α' Βασ", "he_sim": "מלכים א"},
    "12": {"en_sim": "2 Kgs", "zh_sim": "王下", "gr_sim": "Β' Βασ", "he_sim": "מלכים ב"},
    "13": {"en_sim": "1 Chr", "zh_sim": "代上", "gr_sim": "Α' Χρον", "he_sim": "דברי הימים א"},
    "14": {"en_sim": "2 Chr", "zh_sim": "代下", "gr_sim": "Β' Χρον", "he_sim": "דברי הימים ב"},
    "15": {"en_sim": "Ezra", "zh_sim": "拉", "gr_sim": "Εσδρας", "he_sim": "עזרא"},
    "16": {"en_sim": "Neh", "zh_sim": "尼", "gr_sim": "Νεεμ", "he_sim": "נחמיה"},
    "17": {"en_sim": "Esth", "zh_sim": "斯", "gr_sim": "Εσθ", "he_sim": "אסתר"},
    "18": {"en_sim": "Job", "zh_sim": "伯", "gr_sim": "Ιωβ", "he_sim": "איוב"},
    "19": {"en_sim": "Ps", "zh_sim": "诗", "gr_sim": "Ψαλμ", "he_sim": "תהלים"},
    "20": {"en_sim": "Prov", "zh_sim": "箴", "gr_sim": "Παροιμ", "he_sim": "משלי"},
    "21": {"en_sim": "Ecc", "zh_sim": "传", "gr_sim": "Εκκλ", "he_sim": "קהלת"},
    "22": {"en_sim": "Song", "zh_sim": "歌", "gr_sim": "Ασμα", "he_sim": "שיר השירים"},
    "23": {"en_sim": "Is", "zh_sim": "赛", "gr_sim": "Ησαΐας", "he_sim": "ישעיהו"},
    "24": {"en_sim": "Jer", "zh_sim": "耶", "gr_sim": "Ιερ", "he_sim": "ירמיהו"},
    "25": {"en_sim": "Lam", "zh_sim": "哀", "gr_sim": "Θρηνοι", "he_sim": "איכה"},
    "26": {"en_sim": "Ezek", "zh_sim": "结", "gr_sim": "Ιεζεκ", "he_sim": "יחזקאל"},
    "27": {"en_sim": "Dan", "zh_sim": "但", "gr_sim": "Δανιηλ", "he_sim": "דניאל"},
    "28": {"en_sim": "Hos", "zh_sim": "何", "gr_sim": "Ωσηε", "he_sim": "הושע"},
    "29": {"en_sim": "Joel", "zh_sim": "珥", "gr_sim": "Ιωηλ", "he_sim": "יואל"},
    "30": {"en_sim": "Amos", "zh_sim": "摩", "gr_sim": "Αμως", "he_sim": "עמוס"},
    "31": {"en_sim": "Obad", "zh_sim": "俄", "gr_sim": "Αβδιου", "he_sim": "עבדיה"},
    "32": {"en_sim": "Jon", "zh_sim": "拿", "gr_sim": "Ιωνας", "he_sim": "יונה"},
    "33": {"en_sim": "Mic", "zh_sim": "弥", "gr_sim": "Μιχαιας", "he_sim": "מיכה"},
    "34": {"en_sim": "Nah", "zh_sim": "鸿", "gr_sim": "Ναουμ", "he_sim": "נחום"},
    "35": {"en_sim": "Hab", "zh_sim": "哈", "gr_sim": "Αββακουμ", "he_sim": "חבקוק"},
    "36": {"en_sim": "Zeph", "zh_sim": "番", "gr_sim": "Σοφονιας", "he_sim": "צפניה"},
    "37": {"en_sim": "Hag", "zh_sim": "该", "gr_sim": "Αγγαιος", "he_sim": "חגי"},
    "38": {"en_sim": "Zech", "zh_sim": "亚", "gr_sim": "Ζαχαριας", "he_sim": "זכריה"},
    "39": {"en_sim": "Mal", "zh_sim": "玛", "gr_sim": "Μαλαχιας", "he_sim": "מלאכי"},
    "40": {"en_sim": "Mt", "zh_sim": "太", "gr_sim": "Ματθ", "he_sim": "מתי"},
    "41": {"en_sim": "Mk", "zh_sim": "可", "gr_sim": "Μαρκ", "he_sim": "מרקוס"},
    "42": {"en_sim": "Lk", "zh_sim": "路", "gr_sim": "Λουκ", "he_sim": "לוקס"},
    "43": {"en_sim": "Jn", "zh_sim": "约", "gr_sim": "Ιωαν", "he_sim": "יוחנן"},
    "44": {"en_sim": "Acts", "zh_sim": "徒", "gr_sim": "Πραξ", "he_sim": "מעשי השליחים"},
    "45": {"en_sim": "Rom", "zh_sim": "罗", "gr_sim": "Ρωμ", "he_sim": "רומיים"},
    "46": {"en_sim": "1 Cor", "zh_sim": "林前", "gr_sim": "Α' Κορινθ", "he_sim": "קורינתים א"},
    "47": {"en_sim": "2 Cor", "zh_sim": "林后", "gr_sim": "Β' Κορινθ", "he_sim": "קורינתים ב"},
    "48": {"en_sim": "Gal", "zh_sim": "加", "gr_sim": "Γαλατ", "he_sim": "גלטים"},
    "49": {"en_sim": "Eph", "zh_sim": "弗", "gr_sim": "Εφεσ", "he_sim": "אפסים"},
    "50": {"en_sim": "Phil", "zh_sim": "腓", "gr_sim": "Φιλιπ", "he_sim": "פיליפים"},
    "51": {"en_sim": "Col", "zh_sim": "西", "gr_sim": "Κολοσ", "he_sim": "קולוסים"},
    "52": {"en_sim": "1 Thes", "zh_sim": "帖前", "gr_sim": "Α' Θεσσαλ", "he_sim": "תסלוניקים א"},
    "53": {"en_sim": "2 Thes", "zh_sim": "帖后", "gr_sim": "Β' Θεσσαλ", "he_sim": "תסלוניקים ב"},
    "54": {"en_sim": "1 Tim", "zh_sim": "提前", "gr_sim": "Α' Τιμοθ", "he_sim": "טימותיוס א"},
    "55": {"en_sim": "2 Tim", "zh_sim": "提后", "gr_sim": "Β' Τιμοθ", "he_sim": "טימותיוס ב"},
    "56": {"en_sim": "Tit", "zh_sim": "多", "gr_sim": "Τιτ", "he_sim": "טיטוס"},
    "57": {"en_sim": "Phlm", "zh_sim": "门", "gr_sim": "Φιλημ", "he_sim": "פילמון"},
    "58": {"en_sim": "Heb", "zh_sim": "来", "gr_sim": "Εβρ", "he_sim": "עברים"},
    "59": {"en_sim": "Jas", "zh_sim": "雅", "gr_sim": "Ιακωβ", "he_sim": "יעקב"},
    "60": {"en_sim": "1 Pet", "zh_sim": "彼前", "gr_sim": "Α' Πέτρ", "he_sim": "פטרוס א"},
    "61": {"en_sim": "2 Pet", "zh_sim": "彼后", "gr_sim": "Β' Πέτρ", "he_sim": "פטרוס ב"},
    "62": {"en_sim": "1 Jn", "zh_sim": "约壹", "gr_sim": "Α' Ιωαν", "he_sim": "יוחנן א"},
    "63": {"en_sim": "2 Jn", "zh_sim": "约贰", "gr_sim": "Β' Ιωαν", "he_sim": "יוחנן ב"},
    "64": {"en_sim": "3 Jn", "zh_sim": "约叁", "gr_sim": "Γ' Ιωαν", "he_sim": "יוחנן ג"},
    "65": {"en_sim": "Jude", "zh_sim": "犹", "gr_sim": "Ιουδα", "he_sim": "יהודה"},
    "66": {"en_sim": "Rev", "zh_sim": "启", "gr_sim": "Αποκ", "he_sim": "התגלות"}
}


def parse_bible_xml(file_path):
    """解析圣经XML文件，返回嵌套字典结构"""
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()

        bible_dict = {}

        # 遍历所有book元素
        for book in root.findall('.//book'):
            book_num = book.get('number')
            if not book_num:
                # 有些XML可能格式不同，尝试另一种方式
                book_num = book.get('id')

            if not book_num:
                continue

            bible_dict[book_num] = {}

            # 遍历所有chapter元素
            for chapter in book.findall('chapter'):
                chapter_num = chapter.get('number')
                if not chapter_num:
                    continue

                bible_dict[book_num][chapter_num] = {}

                # 遍历所有verse元素
                for verse in chapter.findall('verse'):
                    verse_num = verse.get('number')
                    if not verse_num:
                        continue

                    verse_text = verse.text.strip() if verse.text else ""
                    bible_dict[book_num][chapter_num][verse_num] = verse_text

        return bible_dict
    except Exception as e:
        print(f"解析文件 {file_path} 时出错: {e}")
        return {}


def generate_multilingual_output(chinese_dict, english_dict, english_dict2, greek_dict, hebrew_dict,
                                 output_file="multilingual_bible.txt"):
    """生成多语对照输出"""
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            # 遍历所有书籍（1-66）
            iNumber = 0
            for book_num in range(1, 67):
                book_str = str(book_num)

                if book_str not in chinese_dict:
                    print(f"书籍 {book_str} 不在中文圣经中，跳过...")
                    continue

                # 获取书籍缩写
                if book_str not in book_info:
                    print(f"书籍 {book_str} 没有缩写信息，跳过...")
                    continue

                book_zh = book_info[book_str]["zh_sim"]
                book_en = book_info[book_str]["en_sim"]
                book_en2 = book_info[book_str]["en_sim"]
                book_gr = book_info[book_str]["gr_sim"]
                book_he = book_info[book_str]["he_sim"]

                print(f"正在处理书籍 {book_str} ({book_zh}/{book_en})...")

                # 判断是旧约还是新约
                is_old_testament = int(book_num) <= 39

                # 遍历章节
                for chapter_num in sorted(chinese_dict[book_str].keys(), key=int):
                    # 遍历经文
                    for verse_num in sorted(chinese_dict[book_str][chapter_num].keys(), key=int):
                        # 获取经文文本
                        copy_text = ""
                        chinese_text = chinese_dict[book_str][chapter_num].get(verse_num, "")
                        #chinese_text = chinese_text.replace(" ", "")
                        english_text = english_dict.get(book_str, {}).get(chapter_num, {}).get(verse_num, "")
                        english_text2 = english_dict2.get(book_str, {}).get(chapter_num, {}).get(verse_num, "")

                        if is_old_testament:
                            # 旧约：使用希伯来文
                            greek_text = ""
                            hebrew_text = hebrew_dict.get(book_str, {}).get(chapter_num, {}).get(verse_num, "")
                        else:
                            # 新约：使用希腊文
                            greek_text = greek_dict.get(book_str, {}).get(chapter_num, {}).get(verse_num, "")
                            hebrew_text = ""

                        copy_text = (f"【和合本 {book_zh} {chapter_num}:{verse_num}】{chinese_text}\n")
                        copy_text += (f"【ESV {book_en} {chapter_num}:{verse_num}】{english_text2}\n")
                        copy_text += (f"【NIV {book_en} {chapter_num}:{verse_num}】{english_text}\n")
                        # 写入文件，每节经文之间用空行分隔
                        f.write(f"【{book_zh} {chapter_num}:{verse_num}】{chinese_text}\n")
                        f.write(f"【{book_en} {chapter_num}:{verse_num}】{english_text}\n")
                        f.write(f"【{book_en} {chapter_num}:{verse_num}】{english_text2}\n")


                        if is_old_testament:
                            if hebrew_text:
                                copy_text += f"【Hebrew Leningrad Codex】\n"
                                str_he = f"【{book_he} {verse_num}:{chapter_num}】{hebrew_text}\n"
                                f.write(str_he)
                                copy_text += str_he
                            else:
                                copy_text += f"【Hebrew Leningrad Codex】\n"
                                str_he =f"【{book_he} {verse_num}:{chapter_num}】\n"
                                f.write(str_he)
                                copy_text +=str_he
                        else:
                            if greek_text:
                                f.write(f"【SBL {book_gr} {chapter_num}:{verse_num}】{greek_text}\n")
                                copy_text +=(f"【SBL {book_gr} {chapter_num}:{verse_num}】{greek_text}\n")
                            else:
                                f.write(f"【SBL {book_gr} {chapter_num}:{verse_num}】\n")
                                copy_text +=(f"【SBL {book_gr} {chapter_num}:{verse_num}】\n")

                        f.write("\n")
                        iNumber = iNumber + 1
                        print(iNumber)
                        print(copy_text)
                        pyperclip.copy(copy_text)
                        time.sleep(1)




        print(f"输出已保存到 {output_file}")
        return True
    except Exception as e:
        print(f"生成输出文件时出错: {e}")
        return False


def main():
    # 文件路径
    chinese_file = "ChineseSimplifiedBible.xml"
    english_file = "EnglishNIVBible.xml"
    greek_file = "GreekSBLGNTBible.xml"
    hebrew_file = "HebrewLeningradCodexBible.xml"
    english_file2 = "EnglishESVBible.xml"

    # 检查文件是否存在
    files = {
        "中文": chinese_file,
        "英文": english_file,
        "英文2": english_file2,
        "希腊文": greek_file,
        "希伯来文": hebrew_file
    }

    for lang, file in files.items():
        if not os.path.exists(file):
            print(f"警告：{lang}圣经文件 {file} 不存在")

    # 解析XML文件
    print("正在解析中文圣经...")
    chinese_dict = parse_bible_xml(chinese_file) if os.path.exists(chinese_file) else {}

    print("正在解析英文圣经...")
    english_dict = parse_bible_xml(english_file) if os.path.exists(english_file) else {}

    print("正在解析英文圣经...")
    english_dict2 = parse_bible_xml(english_file2) if os.path.exists(english_file2) else {}

    print("正在解析希腊文圣经...")
    greek_dict = parse_bible_xml(greek_file) if os.path.exists(greek_file) else {}

    print("正在解析希伯来文圣经...")
    hebrew_dict = parse_bible_xml(hebrew_file) if os.path.exists(hebrew_file) else {}

    # 检查解析结果
    print(f"中文圣经解析结果: {len(chinese_dict)} 本书")
    print(f"英文圣经解析结果: {len(english_dict)} 本书")
    print(f"英文圣经解析结果: {len(english_dict2)} 本书")
    print(f"希腊文圣经解析结果: {len(greek_dict)} 本书")
    print(f"希伯来文圣经解析结果: {len(hebrew_dict)} 本书")

    # 生成输出
    print("正在生成多语对照文件...")
    success = generate_multilingual_output(chinese_dict, english_dict,english_dict2, greek_dict, hebrew_dict, "bilingual_bible.txt")

    if success:
        print("完成！")
    else:
        print("生成文件时出错")


if __name__ == "__main__":
    main()