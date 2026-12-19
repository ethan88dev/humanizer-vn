# Ghi chú chuyển đổi từ bản tiếng Trung sang bản tiếng Việt

Tài liệu này ghi lại quyết định cho từng mẫu trong 36 mẫu của [jiji262/humanizer-chinese](https://github.com/jiji262/humanizer-chinese) (bản 1.0.0), cùng 9 mẫu riêng của tiếng Việt được thêm vào. Mỗi mẫu tiếng Trung nhận một trong hai quyết định: giữ và viết lại bằng ví dụ tiếng Việt, hoặc bỏ kèm lý do. Các mẫu chỉ tiếng Việt mới có được ghi ở bảng thứ hai.

Kết quả là bản tiếng Việt **giữ 35 mẫu, bỏ 1 mẫu và thêm 9 mẫu**, tổng cộng 44 mẫu. Không có ví dụ nào được dịch máy từ tiếng Trung. Phần lớn ví dụ được viết lại bằng tiếng Việt từ ý của ví dụ bản tiếng Trung hoặc của danh mục 77 mẫu, có đổi bối cảnh cho hợp với người đọc Việt; chín ví dụ là câu thật trích từ bài tiếng Việt đã đăng.

## Nguồn đã đối chiếu

- **Bản tiếng Trung** [jiji262/humanizer-chinese](https://github.com/jiji262/humanizer-chinese) và **bản gốc tiếng Anh** [blader/humanizer](https://github.com/blader/humanizer). Bản tiếng Trung được làm từ blader/humanizer v2.9.1 (33 mẫu). Bản hiện hành của blader là v5.0.0 với 26 mẫu đã sắp xếp lại; bản tiếng Việt bám theo bản tiếng Trung vì đó là bản được fork.
- **Danh mục 77 mẫu tiếng Việt** (mã A01 đến G07) hợp nhất từ bốn skill MIT: [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi), [vn-humanize](https://github.com/andyluu98/vn-humanize), [vietnamizer](https://github.com/finolabs/vietnamizer) và [humanizer-vietnam](https://github.com/elderblack/humanizer-vietnam). Cột "Đối chiếu" bên dưới ghi mã của danh mục này. Bản tiếng Việt học cách phân loại và ngoại lệ của danh mục; một số ví dụ mượn ý của ví dụ trong danh mục rồi viết lại với bối cảnh khác.
- **Danh sách từ sáo và luật cấu trúc của đội biên tập** (danh sách từ cấm tiếng Việt, các luật P1 đến P19 của trình lint), hiệu chỉnh trên bài đã đăng.
- **Chuẩn văn xuôi của đội**, gồm bảy điều phỏng theo chuẩn văn xuôi của DeepSeek và phần đội bổ sung từ điều 8 đến điều 12 (loại a đến g).
- **Lần chấm ngày 18/12/2026 trên 25 bài đã đăng** trên Facebook cá nhân, Substack ThuongTin.Com và kênh video Thân Tâm Tuệ, cùng 6 cặp bài trước và sau khi sửa. Chín ví dụ trong skill là câu thật lấy từ đây.

## Bảng chuyển đổi 36 mẫu tiếng Trung

| # Trung | Mẫu tiếng Trung | Quyết định | Mẫu Việt | Đối chiếu | Ghi chú |
|---|---|---|---|---|---|
| 1 | 意义拔高与宏大叙事 (thổi phồng ý nghĩa) | Giữ | 1 | D03; từ cấm "đóng vai trò quan trọng", "kỷ nguyên mới" | Ví dụ viết lại với bối cảnh Việt. |
| 2 | 宏大时代开场 (mở bài thời đại) | Giữ | 2 | A04; từ cấm "trong thời đại 4.0" | Tiếng Việt có biến thể riêng rất phổ biến là "thời đại 4.0". |
| 3 | 句尾升华小句 (đuôi câu tô vẽ) | Giữ | 3 | D04 | "体现了, 彰显了" tương ứng với ", qua đó thể hiện", ", góp phần". |
| 4 | 宣传腔与导游词 (giọng quảng cáo) | Giữ | 4 | D05 | Lớp từ du lịch tiếng Việt: "nằm giữa lòng", "non nước hữu tình". |
| 5 | 模糊归因 (nguồn mơ hồ) | Giữ | 5 | D06; chuẩn văn xuôi điều 10 | Ví dụ thật từ caption "Tuần 7 ngày". Thêm ranh giới với lời nêu giới hạn thật. |
| 6 | 知名度堆砌 (khoe danh tiếng) | Giữ | 6 | D06 | Bản Trung bỏ luôn số người theo dõi trong ví dụ sau; bản Việt giữ con số để không mất dữ kiện. |
| 7 | 套路化"挑战与展望" (thách thức và triển vọng) | Giữ | 7 | D03 | Bản sau giữ mệnh đề "vị trí thuận lợi" mà bản Trung đã bỏ. |
| 8 | 万能升华结尾 (kết bài sáo) | Giữ, mở rộng | 8 | A09; chuẩn văn xuôi điều 8 (loại f) | Thêm câu hỏi kết quay về bài học. Ví dụ thật từ caption về kính Hubble. |
| 9 | AI 高频词与互联网黑话 (từ vựng AI) | Giữ | 9 | D01; từ cấm; chuẩn văn xuôi điều 4 | Ví dụ sau của bản Trung tự thêm "mỗi bài tiết kiệm nửa giờ"; bản Việt không thêm số. |
| 10 | 讲义腔路标词 (từ nối kiểu giáo trình) | Giữ | 10 | B06; lần chấm Substack ("Nghĩa là", "Tức là") | Bỏ số liệu CCL 2023 vì chỉ đo trên tiếng Trung. |
| 11 | 二分否定强调 (không phải X mà là Y) | Giữ | 11 | B01, B02; từ cấm; luật P2 | Thêm khuôn "X là một việc, Y là việc khác" và "Không X. Y.". Ví dụ thật từ bài Substack W45. |
| 12 | 排比对仗堆砌与强行三段式 (bộ ba, đối ngẫu) | Giữ | 12 | B04; luật P3 | Tiếng Việt liệt kê ba thứ là bình thường nên chỉ sửa bộ ba rỗng. Bỏ số liệu đo trên tiếng Trung. Ví dụ thật từ bài Skydive. |
| 13 | 系动词回避 (né "là, có") | Giữ | 13 | D08 | Lớp từ Việt: "đóng vai trò là", "tọa lạc tại", "sở hữu". |
| 14 | 同义词轮换 (đổi từ đồng nghĩa) | Giữ | 14 | D11 | Thêm trôi thuật ngữ ("cơ sở dữ liệu" và "database"). |
| 15 | 伪跨度与伪穷举 (phạm vi giả) | Giữ | 15 | D09 | Ví dụ viết lại với bối cảnh Việt. |
| 16 | 欧化翻译腔 (văn dịch kiểu Âu) | Giữ, đổi trọng tâm | 16 | C01, C04, C08; luật P12 | Tiếng Trung soi chữ "被"; tiếng Việt soi "được, bị... bởi", "Điều này", chuỗi "của", vật làm chủ ngữ. |
| 17 | 万能动词公文腔 (động từ rỗng) | Giữ | 17 | C02, C03; từ cấm "một cách hiệu quả" | Thêm "một cách + tính từ" và danh từ hóa bằng "việc, sự". |
| 18 | 填充短语与过度对冲 (chữ lót, rào đón) | Giữ | 18 | B12; chuẩn văn xuôi điều 3 | Ví dụ thật từ bài về máy ảo, minh họa luôn lỗi mất mệnh đề ở lần sửa đầu. |
| 19 | 均质书面腔 (giọng sách vở đều đều) | Giữ, đổi trọng tâm | 19 | D10; luật P19 | Tiếng Trung soi việc thiếu khẩu ngữ và trợ từ; tiếng Việt soi lớp Hán-Việt nặng đặt sai chỗ. Bỏ số liệu CCL. |
| 20 | 模板段落与均匀节奏 (nhịp đều) | Giữ | 25 | B07; luật P13; chuẩn văn xuôi điều 10 | Bản sau không thêm ý mới (bản Trung tự thêm "khó nhất là quản lý"). |
| 21 | 小标题过度包装与编号泛滥 (tiêu đề khẩu hiệu) | Giữ | 26 | E06, E07 | Thêm Title Case, vốn là thói quen tiếng Anh hay lọt vào tiếng Việt. |
| 22 | 路标句、预告与标题后热身 (câu dẫn báo trước) | Giữ | 27 | A05, A06; từ cấm "hãy cùng tìm hiểu" | Ví dụ sau của bản Trung có nội dung không có trong ví dụ trước; bản Việt dùng ví dụ đã có sẵn dữ kiện. |
| 23 | 人造金句与断句造势 (câu chốt, câu cụt) | Giữ | 28 | B03; luật P7 | Thêm câu chốt đứng riêng trước đường link. Ví dụ thật từ bài về máy ảo. |
| 24 | 格言公式 (châm ngôn) | Giữ | 29 | D02, C09 | Thêm câu "chưa chắc" làm câu chốt, gặp trong lần chấm Substack. |
| 25 | 假坦诚开场钩子 (giả thẳng thắn) | Giữ | 30 | A05, E02 | Gộp dấu hai chấm dọn đường ("Điều kiện:"). Ví dụ thật từ bài Skydive. |
| 26 | 以变更为锚的写作 (viết theo thay đổi) | Giữ | 31 | A03 | Ví dụ sau của bản Trung thêm "bảng băm, O(1)"; bản Việt không thêm. |
| 27 | 破折号滥用与错排 (gạch ngang) | Giữ, đảo luật | 35 | E01; luật P1 | Tiếng Trung coi gạch ngang là dấu chuẩn; tiếng Việt không dùng gạch ngang dài trong văn xuôi. |
| 28 | 引号强调癖 (ngoặc kép rào đón) | Giữ | 36 | E04 | Ví dụ viết lại, bỏ phần đối lập giả có trong ví dụ Trung. |
| 29 | 加粗滥用与加粗小标题列表 (in đậm) | Giữ | 37 | B11, E07 | |
| 30 | emoji 装饰 (emoji) | Giữ | 38 | E06; luật P6 | Giữ ngoại lệ cặp ❌ và ✅ so trước sau. |
| 31 | 全角半角混用与标点错配 (toàn và bán độ rộng) | **Bỏ** | không có | không có | Chữ Quốc ngữ là chữ Latinh, không có ký tự toàn độ rộng và bán độ rộng, cũng không có chuyện ngoặc 「」. Lỗi cùng loại trong tiếng Việt (dấu câu và cách viết số theo tiếng Anh, bất nhất chính tả) được tách thành mẫu mới 39. |
| 32 | 对话残留 (rác chatbot) | Giữ | 40 | A01 | |
| 33 | 知识截止声明与臆测填空 (giới hạn kiến thức) | Giữ | 41 | A10 | |
| 34 | 谄媚语气 (giọng nịnh) | Giữ | 42 | A01 | |
| 35 | 假互动与引流结尾 (mời tương tác) | Giữ | 43 | A09; từ cấm; luật P8, P10; chuẩn văn xuôi điều 8 | Thêm ngoại lệ câu hỏi kết cụ thể và hashtag bắt buộc. |
| 36 | 骑墙不表态 (ba phải) | Giữ | 44 | B09 | Ví dụ sau của bản Trung tự bịa lý do chọn; bản Việt đặt dữ kiện ngay trong ví dụ trước. |

## Chín mẫu tiếng Việt mới

| Mẫu Việt | Tên | Đối chiếu | Lý do thêm |
|---|---|---|---|
| 20 | Chữ đệm dịch: "một", "các", "những", "của bạn" | C06 | Tiếng Trung không có mạo từ hay số nhiều bắt buộc nên bản Trung không có mẫu này; văn dịch từ tiếng Anh sang tiếng Việt thì gặp rất nhiều. |
| 21 | Cụm dịch từng chữ từ tiếng Anh | C09; từ cấm "mở khóa tiềm năng", "trải nghiệm liền mạch" | Văn AI tiếng Việt thường được sinh qua tư duy tiếng Anh nên mang theo thành ngữ Anh dịch sát. |
| 22 | Cặp từ đôi chất đống | B05; từ cấm "đa dạng và phong phú" | Tiếng Việt giàu từ ghép đẳng lập, và mô hình lạm dụng đúng lớp từ này. |
| 23 | Câu cụt vì cắt chữ | C10, C11, C12; ghi chú lint về cụm cắt gọn kiểu dịch máy | Thiếu bổ ngữ "được, ra", thiếu "nên, thì", cắt từ ghép là lỗi riêng của ngữ pháp tiếng Việt và cũng là lỗi hay sinh ra khi sửa quá tay. |
| 24 | Trượt ngôi "bạn" và xưng hô lệch | F01 | Hệ xưng hô tiếng Việt theo quan hệ; tiếng Trung và tiếng Anh không có vấn đề này ở cùng mức. |
| 32 | Kể quá trình suy nghĩ và tự biện hộ | A03; chuẩn văn xuôi điều 2 (loại a); lần chấm 25 bài | Đây là loại lỗi gặp trong cả ba kênh đã chấm. Ví dụ thật từ bài về máy ảo. |
| 33 | Câu hỏi tu từ tự trả lời | A07; chuẩn văn xuôi điều 9 (loại g); luật P4, P5 | Bản Trung chỉ nhắc kiểu này bên trong mẫu 25; lần chấm cho thấy nó đủ thường gặp để thành mẫu riêng. |
| 34 | Giải nghĩa chen ngang và định nghĩa kiểu từ điển | B10, F08; luật P17; lần chấm Facebook và Substack | Lần chấm gặp nhiều câu định nghĩa chèn giữa bài và cụm giải nghĩa chen giữa câu. Ví dụ thật từ bài về máy ảo. |
| 39 | Dấu câu và chính tả theo thói tiếng Anh | E03, E08 | Thay chỗ cho mẫu 31 của bản tiếng Trung, mẫu đã bị bỏ: dấu phẩy trước "và", dấu ngăn hàng nghìn kiểu Anh, trộn "hòa" với "hoà". |

## Những phần khác đã đổi

- **Bỏ mục "模型指纹速查"** (đặc điểm văn AI của DeepSeek, GPT, Claude, Wenxin Yiyan, Kimi, Doubao và Tongyi Qianwen). Mục này mô tả văn tiếng Trung của các mô hình Trung Quốc, và chưa có dữ liệu tiếng Việt nào để kiểm chứng.
- **Bỏ các số liệu đo trên tiếng Trung** (CCL 2023, HC3, bài đo của trang Huxiu, phê bình của Dư Quang Trung về "进行, 作出"). Không chuyển số đo của ngôn ngữ này sang ngôn ngữ khác.
- **Cổng thể loại** thêm một dòng riêng cho công văn hành chính, theo cách danh mục tiếng Việt tách hồ sơ công văn.
- **Đừng sửa nhầm** thêm phương ngữ, tiếng Anh trong tài liệu nội bộ của dân kỹ thuật và lời thoại có gạch đầu dòng; bỏ các mục chỉ có ở tiếng Trung (thành ngữ bốn chữ, ngoặc 「」 của Hồng Kông và Đài Loan, khoảng trắng giữa chữ Hán và chữ Latinh).
- **Chống sửa quá tay** thêm ba mục rút từ lần chấm: không làm yếu hay làm mạnh mức chắc chắn, không cắt thành câu cụt, và đổi khuôn giữa các bài. Thêm luật không lừa máy dò, theo danh mục tiếng Việt.
- **Nhiệm vụ** thêm việc lập danh sách mệnh đề trước khi sửa (chuẩn văn xuôi điều 1 và điều 12), vì 3 trong 6 bài sửa lại trong lần chấm bị trượt do mất mệnh đề.
- **Gạch ngang dài**: luật của mẫu giọng không được phép giữ gạch ngang dài, khác với bản Trung.

## Ví dụ lấy từ bài thật

Chín ví dụ là câu thật từ bài đã đăng, được trích ngắn: mẫu 5 và 8 (kênh Thân Tâm Tuệ), mẫu 11 (Substack), mẫu 12, 18, 28, 30, 32 và 34 (Facebook cá nhân). Ba mươi lăm ví dụ còn lại được viết lại bằng tiếng Việt từ ý của ví dụ bản tiếng Trung hoặc của danh mục 77 mẫu, có đổi bối cảnh; ví dụ mẫu 23 viết lại hoàn toàn để không trùng câu của danh mục. Danh sách mệnh đề trước và sau của cả 44 ví dụ nằm ở [menh-de-vi-du.md](menh-de-vi-du.md).
