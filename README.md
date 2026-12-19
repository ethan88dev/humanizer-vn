# Humanizer tiếng Việt (humanizer-vietnamese)

Skill này gỡ dấu vết văn AI trong văn bản tiếng Việt, để câu chữ đọc như người Việt viết mà nội dung vẫn giữ nguyên. Đây là bản Việt hóa của [jiji262/humanizer-chinese](https://github.com/jiji262/humanizer-chinese), vốn là bản tiếng Trung của [blader/humanizer](https://github.com/blader/humanizer) (dựa trên trang Wikipedia "Signs of AI writing"). Cả 36 mẫu của bản tiếng Trung đã được đối chiếu từng mẫu với tiếng Việt: 35 mẫu được giữ và viết lại bằng ví dụ tiếng Việt, 1 mẫu bị bỏ, và 9 mẫu riêng của tiếng Việt được thêm vào, thành **44 mẫu văn AI tiếng Việt**.

Toàn bộ skill nằm trong một tệp Markdown (`SKILL.md`), nên chạy được trong bất kỳ môi trường agent nào đọc được skill dạng Markdown.

## Khác gì bản tiếng Trung

Quyết định cho từng mẫu được ghi trong [docs/ghi-chu-chuyen-doi.md](docs/ghi-chu-chuyen-doi.md). Tóm tắt như sau:

- **Giữ 35 mẫu** và viết lại bằng ví dụ tiếng Việt. Không có ví dụ nào được dịch máy từ tiếng Trung. Chín ví dụ là câu thật trích từ bài đã đăng (Facebook cá nhân, Substack ThuongTin.Com, kênh video Thân Tâm Tuệ). Các ví dụ còn lại được viết lại bằng tiếng Việt từ ý của ví dụ bản tiếng Trung hoặc của danh mục 77 mẫu, có đổi bối cảnh.
- **Bỏ 1 mẫu**: mẫu 31 của bản tiếng Trung về chữ toàn độ rộng và bán độ rộng, vì chữ Quốc ngữ là chữ Latinh nên không có lỗi này.
- **Thêm 9 mẫu riêng của tiếng Việt**: chữ đệm dịch "một, các, của bạn" (mẫu 20), cụm dịch từng chữ từ tiếng Anh (21), cặp từ đôi chất đống (22), câu cụt vì cắt chữ (23), trượt ngôi "bạn" (24), kể quá trình suy nghĩ (32), câu hỏi tu từ tự trả lời (33), giải nghĩa chen ngang (34), và dấu câu, chính tả theo thói tiếng Anh (39).
- **Đảo luật gạch ngang dài.** Tiếng Trung coi gạch ngang là dấu câu chuẩn nên chỉ chặn khi lạm dụng. Tiếng Việt hiếm khi dùng gạch ngang dài trong văn xuôi, nên bản này không dùng nó trong văn xuôi, kể cả khi mẫu giọng của người dùng có dùng (mẫu 35).
- **Đổi trọng tâm hai mẫu.** Văn dịch kiểu Âu của tiếng Trung xoay quanh chữ "被"; ở tiếng Việt, nó là "được, bị... bởi", "Điều này" và chuỗi "của" (mẫu 16). Giọng sách vở của tiếng Trung là thiếu khẩu ngữ; ở tiếng Việt, nó là lớp Hán-Việt nặng đặt sai chỗ (mẫu 19).
- **Thêm quy tắc giữ đủ mệnh đề.** Trước khi sửa, người biên tập liệt kê mọi mệnh đề của đoạn, rồi so lại sau khi sửa. Danh sách mệnh đề của cả 44 ví dụ nằm trong [docs/menh-de-vi-du.md](docs/menh-de-vi-du.md).
- **Bỏ mục đặc điểm văn AI theo từng mô hình** và các số liệu đo trên tiếng Trung, vì chưa có dữ liệu tiếng Việt để kiểm chứng.
- **Sửa các ví dụ có dữ kiện tự thêm.** Một số ví dụ "sau" của bản tiếng Trung có con số hay lý do mà ví dụ "trước" không có. Bản tiếng Việt không làm vậy, cho đúng luật không bịa của chính skill.

## Cài đặt

### Skills CLI

```bash
npx skills add ethan88dev/humanizer-vn --global
```

Cập nhật:

```bash
npx skills update humanizer-vietnamese --global
```

Cài cho mọi agent đã cấu hình:

```bash
npx skills add ethan88dev/humanizer-vn --global --agent '*'
```

### Plugin Claude Code

```
/plugin marketplace add ethan88dev/humanizer-vn
/plugin install humanizer-vietnamese@humanizer-vietnamese
```

Sau đó gọi skill bằng `/humanizer-vietnamese:humanizer-vietnamese`.

### Cài tay

Khi chạy, skill chỉ cần tệp `SKILL.md`. Hãy đặt tệp này vào thư mục skill mà môi trường agent của bạn đọc:

```bash
git clone https://github.com/ethan88dev/humanizer-vn.git /duong-dan/toi/skills/humanizer-vietnamese
```

## Cách dùng

```
/humanizer-vietnamese

[dán văn bản cần sửa]
```

```
Sửa giúp tôi đoạn này cho bớt giọng AI: [văn bản]
```

Chỉ vào một tệp để sửa thẳng trên tệp:

```
Gỡ giọng AI trong docs/thong-bao-ra-mat.md
```

### Bám giọng mẫu

Bạn có thể đưa bài tự viết làm mẫu. Skill sẽ phân tích độ dài câu, cách dùng từ, cách xưng hô và thói quen dấu câu của bạn rồi bắt chước, thay vì trả về một bản sạch sẽ nhưng giống mọi bản khác:

```
/humanizer-vietnamese

Đây là mấy đoạn tôi tự viết, dùng để bắt giọng:
[dán 2-3 đoạn của bạn]

Giờ sửa đoạn này theo giọng đó:
[dán văn bản AI]
```

## 44 mẫu (kèm ví dụ trước và sau)

### Một. Mẫu nội dung

| # | Mẫu | Trước | Sau |
|---|------|------|------|
| 1 | **Thổi phồng ý nghĩa** | "đánh dấu bước ngoặt, đặt nền móng vững chắc" | Kể thẳng sự việc |
| 2 | **Mở bài "trong thời đại"** | "Trong thời đại công nghệ 4.0..." | Mở bằng sự việc hay con số cụ thể |
| 3 | **Đuôi bình luận tô vẽ** | ", qua đó thể hiện sâu sắc..." | Bỏ vế tự gán ý nghĩa |
| 4 | **Giọng quảng cáo và tụng ca** | "nằm ẩn mình giữa núi đồi hữu tình" | "nằm giữa vùng đồi núi" |
| 5 | **Nguồn mơ hồ** | "vẫn còn người bàn khác" | Ghi tên nguồn, hoặc bỏ câu |
| 6 | **Khoe danh tiếng** | "cùng nhiều cơ quan báo chí uy tín" | Giữ tên và số, bỏ lời tâng |
| 7 | **Khuôn "thách thức và triển vọng"** | "Dù còn nhiều thách thức... chắc chắn sẽ" | Chỉ giữ vấn đề có thật |
| 8 | **Kết bài rút bài học** | "Trước khi tin một con số, hãy kiểm lại..." | Dừng ở sự việc cụ thể cuối cùng |

### Hai. Mẫu từ ngữ và câu

| # | Mẫu | Trước | Sau |
|---|------|------|------|
| 9 | **Từ vựng AI và ẩn dụ mòn** | "nâng tầm, kiến tạo, hệ sinh thái" | Nói rõ cụ thể đã làm gì |
| 10 | **Từ nối đầu câu dày đặc** | "Bên cạnh đó... Ngoài ra... Hơn nữa..." | Nối bằng mạch nội dung |
| 11 | **Đối lập giả** | "không chỉ là X mà còn là Y" | Nói thẳng ý chính; cả bài giữ khuôn này tối đa một lần |
| 12 | **Bộ ba gượng** | "nhanh chóng, chính xác và hiệu quả" | Bỏ bộ ba rỗng, giữ bộ ba có thật |
| 13 | **Né "là", "có", "ở"** | "đóng vai trò là, sở hữu, tọa lạc tại" | Dùng "là", "có", "ở" |
| 14 | **Đổi từ đồng nghĩa để né lặp** | "nhân vật chính, người hùng, nhân vật trung tâm" | Cần lặp thì cứ lặp |
| 15 | **Phạm vi giả** | "từ sinh viên đến giám đốc" | Nêu thẳng đối tượng thật |
| 16 | **Bị động và đại từ dịch** | "được xét duyệt bởi", "điều này khiến nó" | Người làm đứng đầu câu |
| 17 | **Động từ rỗng và danh từ hóa** | "tiến hành thực hiện việc... một cách kỹ lưỡng" | Dùng một động từ đơn giản |
| 18 | **Rào đón chồng chất và chữ lót** | "phải cân nhắc kỹ" (không nói vì sao) | Nói ra giới hạn cụ thể |
| 19 | **Hán-Việt nặng sai chỗ** | "tham khảo... đưa ra quyết định mua sắm" | "Trước khi mua, nhớ xem kỹ" |
| 20 | **Chữ đệm dịch** | "mở một trình duyệt của bạn" | "mở trình duyệt" |
| 21 | **Cụm dịch từng chữ** | "mở khóa tiềm năng", "ở cuối ngày" | Nói theo cách người Việt nói |
| 22 | **Cặp từ đôi chất đống** | "đa dạng và phong phú" | Giữ một từ chính xác nhất |
| 23 | **Câu cụt vì cắt chữ** | "không giải quyết vấn đề" | "không giải quyết được vấn đề" |
| 24 | **Trượt ngôi "bạn"** | Bài "tôi" chuyển sang giảng cho "bạn" | Giữ một cách xưng hô |

### Ba. Mẫu cấu trúc và nhịp

| # | Mẫu | Trước | Sau |
|---|------|------|------|
| 25 | **Nhịp câu đều tăm tắp** | Đoạn nào cũng câu chủ đề, lý lẽ, câu tóm | Câu dài câu ngắn xen nhau |
| 26 | **Tiêu đề khẩu hiệu** | "Chìa Khóa Vàng: Chiến Lược..." | Tiêu đề giản dị, viết hoa chữ đầu |
| 27 | **Câu dẫn báo trước** | "Hãy cùng điểm qua chi tiết" | Vào thẳng nội dung |
| 28 | **Câu chốt một dòng** | Câu đứng riêng nói lại ý đã có | Bỏ câu chốt |
| 29 | **Châm ngôn rỗng** | "Biết thì rẻ, làm được mới đắt" | Viết thành nhận định cụ thể |
| 30 | **Nhãn báo giọng, dấu hai chấm dọn đường** | "Nói thật nhé:", "Điều kiện:" | Viết thành câu có chủ vị |
| 31 | **Viết theo thay đổi** | "được thêm vào để thay thế cách cũ" | Tả hiện trạng |
| 32 | **Kể quá trình suy nghĩ** | "đo ra thế này", "tôi suy ra" | Nói điều đang đúng |
| 33 | **Câu hỏi tu từ tự trả lời** | "Vậy lãi kép là gì?" | Nói thẳng câu trả lời |
| 34 | **Giải nghĩa chen ngang** | "Lệnh ps, một cách xem..., chỉ báo..." | Tách thành câu có chủ vị |

### Bốn. Mẫu dấu câu và trình bày

| # | Mẫu | Trước | Sau |
|---|------|------|------|
| 35 | **Gạch ngang dài** | Gạch ngang dài chèn giữa câu | Dấu phẩy, dấu chấm hoặc ngoặc đơn |
| 36 | **Ngoặc kép rào đón** | "lắng nghe", "đồng hành" trong ngoặc | Chỉ dùng cho trích dẫn, tên riêng, mỉa mai |
| 37 | **In đậm và gạch đầu dòng gắn nhãn** | Nhãn in đậm rồi câu lặp lại nhãn | Viết thành câu liền |
| 38 | **Emoji trang trí** | 🚀 và 💡 ở đầu mỗi dòng | Bỏ, để câu chữ tự chia ý |
| 39 | **Dấu câu và chính tả theo tiếng Anh** | "75,000 đồng", "A, B, và C" | "75.000 đồng", "A, B và C" |

### Năm. Mẫu rác hội thoại

| # | Mẫu | Trước | Sau |
|---|------|------|------|
| 40 | **Rác chatbot** | "Chắc chắn rồi! Dưới đây là..." | Xóa cả câu |
| 41 | **Giới hạn kiến thức rồi tự đoán** | "chưa có nhiều thông tin... nhiều khả năng" | Nói rõ điều chưa biết |
| 42 | **Giọng nịnh** | "Đây là một câu hỏi rất hay!" | Vào thẳng nội dung |
| 43 | **Mời tương tác và hashtag** | "Còn bạn thì sao? Để lại bình luận nhé!" | Bỏ, hoặc hỏi một việc cụ thể |
| 44 | **Ba phải** | "Mỗi cách đều có ưu và nhược điểm riêng" | Chọn một bên, hoặc nêu điều kiện |

## Thiết kế cốt lõi

- **Giữ đủ mệnh đề.** Bản sửa phải còn đủ ai làm gì, điều kiện, thời điểm, mức chắc chắn, ngoại lệ, con số và nguồn. Ít chữ hơn chưa chắc đã tốt hơn.
- **Không bịa.** Bản sửa không được thêm dữ kiện, tên người, con số, ngày tháng, lời trích hay trải nghiệm ngôi thứ nhất mà bản gốc không có. Chi tiết cụ thể phải đến từ bản gốc hoặc từ người viết.
- **Cổng thể loại.** Với văn bách khoa, tài liệu kỹ thuật và công văn, giọng trung tính giản dị chính là giọng người đúng, nên skill không chèn "tôi nghĩ" vào đó. Hơi người chỉ dành cho những thể loại cần giọng riêng.
- **Nhìn cả cụm.** Một dấu hiệu lẻ không đủ để kết luận, vì người thật cũng dùng bộ ba hay từ nối. Nhiều dấu hiệu đứng cùng nhau mới đáng sửa. Skill có danh sách những trường hợp đúng tiếng Việt mà dễ bị sửa nhầm, như lời lẽ công văn, phương ngữ hay câu không chủ ngữ.
- **Chống sửa quá tay.** Giọng khẩu ngữ giả, lỗi chính tả cố tình hay câu cụt vì cắt quá tay cũng là dấu vết văn máy. Skill có một danh sách riêng để tự soát.
- **Vòng tự soát.** Quy trình đi qua bản nháp, bốn câu tự hỏi (còn chỗ nào lộ văn AI, có bịa gì không, có mất mệnh đề không, có sửa quá tay không), bản cuối, rồi đọc thành tiếng.

## Kiểm tra gói

```bash
python3 scripts/validate-package.py
```

Lệnh này kiểm tra frontmatter của `SKILL.md`, khớp phiên bản giữa `SKILL.md`, README và `.claude-plugin/plugin.json`, đủ 44 mẫu được đánh số liên tục trong cả `SKILL.md` lẫn README, đủ 36 dòng trong bảng chuyển đổi, đủ 44 mục trong danh sách mệnh đề, và không có gạch ngang dài trong văn xuôi ngoài các ví dụ "trước".

## Ghi công

- **blader/humanizer** của Siqi Chen là bản gốc tiếng Anh, theo giấy phép MIT.
- **jiji262/humanizer-chinese** là bản tiếng Trung mà kho này fork, theo giấy phép MIT.
- Cách phân loại mẫu tiếng Việt được đối chiếu với danh mục 77 mẫu hợp nhất từ bốn skill MIT: [anhnx000/viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi), [andyluu98/vn-humanize](https://github.com/andyluu98/vn-humanize), [finolabs/vietnamizer](https://github.com/finolabs/vietnamizer) và [elderblack/humanizer-vietnam](https://github.com/elderblack/humanizer-vietnam). Một số câu ví dụ trong kho này mượn ý của ví dụ trong danh mục đó rồi viết lại với bối cảnh khác.
- Ví dụ thật được trích ngắn từ bài đã đăng công khai trên Facebook cá nhân, Substack ThuongTin.Com và kênh video Thân Tâm Tuệ.

## Lịch sử phiên bản

- **1.0.0** - Bản tiếng Việt đầu tiên, fork từ jiji262/humanizer-chinese 1.0.0. Đối chiếu cả 36 mẫu tiếng Trung: giữ 35 mẫu, bỏ 1 mẫu (chữ toàn độ rộng và bán độ rộng), thêm 9 mẫu riêng của tiếng Việt, thành 44 mẫu. Thêm quy tắc giữ đủ mệnh đề kèm danh sách mệnh đề cho mọi ví dụ, đảo luật gạch ngang dài, bỏ mục đặc điểm theo mô hình, và sửa các ví dụ "sau" của bản tiếng Trung có dữ kiện tự thêm.

## Giấy phép

MIT. Xem [LICENSE](LICENSE).
