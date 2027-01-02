# 止めた（2027-01-02）。国立国会図書館サーチの robots.txt が /api を断っている。
# 書誌の年は、次世代デジタルライブラリーの検索結果に付く刊行年（publishyear）と、本の頁そのものの刊記で読む。
# 国立国会図書館サーチの API（ndlsearch.ndl.go.jp/api/）にはつながない。別の道でも回り込まない。
raise RuntimeError("ndlcat は使わない：ndlsearch.ndl.go.jp の robots.txt が /api を断っている。書誌の年は ndldl の publishyear と本の刊記で読み、確かめられなければ「書誌では確かめていない」と書く。")
