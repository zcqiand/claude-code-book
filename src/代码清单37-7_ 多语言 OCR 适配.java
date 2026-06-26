private Tesseract buildTesseract(File imageFile) {
    Tesseract t = new Tesseract();
    t.setDatapath("/usr/share/tesseract-ocr/4.00/tessdata");

    // 按文件名前缀判断语言
    String name = imageFile.getName().toLowerCase();
    String lang = "chi_sim+eng";                                 -- 默认中英文
    if (name.startsWith("oversea-")) lang = "eng";                -- 英文发票
    else if (name.startsWith("japan-")) lang = "jpn";             -- 日文发票
    else if (name.startsWith("korea-")) lang = "kor";             -- 韩文发票

    t.setLanguage(lang);
    return t;
}