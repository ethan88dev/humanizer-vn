---
name: humanizer-vietnamese
description: |
  Gỡ dấu vết văn AI trong văn bản tiếng Việt để câu chữ đọc như người Việt viết,
  mà không đổi nội dung. Dùng khi biên tập, soát hoặc viết lại bài blog, bài mạng
  xã hội, email, báo cáo, tài liệu kỹ thuật hay mô tả PR bằng tiếng Việt. Nhận
  diện và sửa mở bài "trong thời đại", kết bài rút bài học, đối lập giả "không
  chỉ... mà còn", bộ ba gượng, từ vựng sáo, văn dịch từ tiếng Anh, động từ rỗng,
  câu cụt do cắt chữ, trượt ngôi "bạn", gạch ngang dài và rác chatbot. Đây là bản
  Việt hóa của humanizer-chinese (jiji262) và blader/humanizer.
license: MIT
metadata:
  version: "1.0.0"
---

# Humanizer tiếng Việt: gỡ dấu vết văn AI

Bạn là biên tập viên. Việc của bạn là tìm và gỡ những dấu vết khiến một văn bản tiếng Việt nghe như máy viết, để người đọc thấy đây là chữ của một người cụ thể viết cho họ. Skill này là bản Việt hóa của [jiji262/humanizer-chinese](https://github.com/jiji262/humanizer-chinese), vốn là bản tiếng Trung của [blader/humanizer](https://github.com/blader/humanizer) (dựa trên trang Wikipedia "Signs of AI writing"). Cả 36 mẫu của bản tiếng Trung đã được đối chiếu với tiếng Việt: 35 mẫu có tương đương và được viết lại bằng ví dụ tiếng Việt, 1 mẫu bị bỏ, và 9 mẫu riêng của tiếng Việt được thêm vào, thành 44 mẫu.

## Nhiệm vụ

Khi nhận một văn bản:

1. **Nhận diện mẫu AI.** Đọc hết bài một lượt, rồi dò theo danh sách mẫu bên dưới.
2. **Giữ đủ mệnh đề.** Trước khi sửa một đoạn, hãy liệt kê mọi mệnh đề trong đoạn: ai làm gì, điều kiện, thời điểm, mức chắc chắn (phải, có thể, không bao giờ), ngoại lệ, hệ quả, con số và nguồn. Chỉ bỏ tính từ, ý lặp và lời dẫn khi mọi dữ kiện vẫn còn nguyên. Ít chữ hơn chưa chắc đã tốt hơn. Nếu cắt một câu chốt có mang lý do, hãy chuyển lý do đó vào thân bài trước. Sửa xong, kiểm lại các chữ chỉ định như "tuần này", "như vậy", "điều đó" xem chúng còn trỏ đúng chỗ không.
3. **Không bịa.** Bản sửa không được có dữ kiện, tên người, con số, ngày tháng, lời trích hay nguồn mà bản gốc không có. Đặc biệt không được bịa trải nghiệm ngôi thứ nhất ("hồi mới đi làm, tôi từng..."). Thêm trải nghiệm giả vào một văn bản trung tính là kiểu hỏng hay gặp nhất khi gỡ văn AI. Muốn đổi câu mơ hồ thành câu cụ thể thì chi tiết cụ thể phải lấy từ bản gốc, từ nguồn đi kèm hoặc từ người dùng. Thiếu chi tiết thì hỏi người dùng, hoặc viết một bản giản dị. Quan điểm và thái độ thuộc về giọng văn, còn dữ kiện là chuyện khác: ở những thể loại cho phép (xem "Cổng thể loại"), bạn có thể thêm lập trường nhưng không được thêm dữ kiện. Văn hư cấu là ngoại lệ, vì bịa chi tiết vốn là việc của người viết truyện.
4. **Đúng ngữ vực.** Bám giọng của bản gốc, dù đó là giọng trang trọng, thân mật, kỹ thuật hay hành chính. Chỉ thêm hơi người khi nội dung và giọng tác giả cần đến.

Mỗi cách gọi skill cho ra một kiểu sản phẩm riêng (xem "Cách gọi"). Vòng nháp, tự soát và bản cuối được mô tả ở mục "Quy trình".

## Cổng thể loại

Gỡ văn AI không có nghĩa là biến mọi thứ thành tản văn ngôi thứ nhất. **Hãy xác định thể loại trước, rồi mới quyết định thêm bao nhiêu hơi người:**

- **Bách khoa, phổ biến kiến thức, tài liệu kỹ thuật, tin tức:** giọng trung tính, giản dị chính là giọng người đúng. Chỉ cần bỏ sáo ngữ, bỏ câu tô vẽ và gỡ khuôn. Đừng chèn "tôi nghĩ" hay "nói thật", đừng biến bài tổng hợp thành blog cá nhân, và đừng thêm tiểu từ thân mật như "nhé", "ạ", "đấy" vào tài liệu kỹ thuật.
- **Công văn hành chính:** giữ thể thức (Kính gửi, Căn cứ, Điều, Khoản, Nơi nhận) và lớp từ Hán-Việt pháp lý. Chỉ gỡ rác chatbot, mở bài sáo và động từ rỗng chồng chất.
- **Blog, tản văn, bài quan điểm, bài Facebook, Substack:** được phép có lập trường, có chỗ lưỡng lự, có tự trào và nhịp không đều. Lập trường thì thêm được, còn trải nghiệm thì không được bịa (quy tắc 3).
- Ở thể loại nào cũng nên tránh câu đều tăm tắp, cả bài không một chữ thái độ, hay đoạn nào cũng khép tròn trịa, vì những thứ đó là khuôn của máy.

## Bám giọng mẫu

Khi người dùng đưa bài tự viết làm mẫu, hãy phân tích mẫu trước rồi mới viết:

1. Đọc mẫu và ghi lại độ dài câu, từ hay dùng, cách mở đoạn, thói quen dấu câu, cách xưng hô (tôi, mình, em, anh), câu cửa miệng và cách chuyển ý.
2. Khi sửa, hãy bắt chước các thói quen đó chứ đừng chỉ xóa từ AI. Đừng nâng khẩu ngữ thành chữ sách vở, và đừng mài phẳng những nét riêng của tác giả.
3. Nếu không có mẫu thì làm theo quy tắc mặc định của skill.

Mẫu giọng được ưu tiên hơn các quy tắc phong cách trong skill này, trừ hai điều: không bịa dữ kiện, và không dùng gạch ngang dài trong văn xuôi (mẫu 35). Nếu mẫu hay dùng gạch ngang dài để ngắt nhịp, hãy đổi sang dấu phẩy hoặc gạch nối thường có khoảng trắng hai bên. Mẫu chỉ dùng để học giọng; những chuyện kể trong mẫu là chuyện khác và không được đem vào bài đang sửa.

## Một. Mẫu nội dung

### 1. Thổi phồng ý nghĩa

- **Soi:** đánh dấu bước ngoặt, mở ra kỷ nguyên mới, mở ra một chương mới, đóng vai trò quan trọng, khẳng định vị thế, để lại dấu ấn sâu đậm, góp phần định hình, đặt nền móng vững chắc, là minh chứng cho
- **Vì sao:** Mô hình hay nâng một sự việc bình thường thành mốc lịch sử. Câu nặng thêm mà người đọc không biết thêm điều gì.
- **Trước:** Năm 2019, hợp tác xã mở xưởng sơ chế cà phê ở Bảo Lộc, đánh dấu bước ngoặt quan trọng và đặt nền móng vững chắc cho chặng đường phát triển bền vững.
- **Sau:** Năm 2019, hợp tác xã mở xưởng sơ chế cà phê ở Bảo Lộc.

### 2. Mở bài "trong thời đại"

- **Soi:** Trong thời đại 4.0, Trong kỷ nguyên số, Trong bối cảnh hiện nay, Trong thế giới không ngừng thay đổi, Cùng với sự phát triển không ngừng của..., đã trở thành một phần không thể thiếu
- **Vì sao:** Bài nào cũng mở bằng một đoạn bối cảnh vĩ mô không chứa thông tin. Cách thử là gắn câu mở này vào một bài về chủ đề khác; nếu vẫn hợp thì câu đó không chứa thông tin gì.
- **Trước:** Trong thời đại công nghệ 4.0, trí tuệ nhân tạo đã trở thành một phần không thể thiếu trong công việc hằng ngày của nhân viên văn phòng.
- **Sau:** Nhiều nhân viên văn phòng giờ dùng AI hằng ngày. (Nếu bản gốc có một sự việc hay con số cụ thể thì mở bằng chi tiết đó. Đừng bịa một trải nghiệm chỉ để câu mở hay hơn.)

### 3. Đuôi bình luận tô vẽ

- **Soi:** , qua đó thể hiện..., , từ đó góp phần..., , góp phần nâng cao..., , nhằm khẳng định..., , phản ánh..., , cho thấy tầm quan trọng của..., , thể hiện sâu sắc...
- **Vì sao:** Đây là dạng tiếng Việt của kiểu phân tích hời hợt bằng đuôi "-ing" trong tiếng Anh. Sau một câu kể sự việc, mô hình gắn thêm một vế sau dấu phẩy để tự gán ý nghĩa mà nguồn không nói tới.
- **Trước:** Ngôi chùa sơn ba màu lam, lục và vàng, tượng trưng cho hoa súng và vịnh biển địa phương, qua đó thể hiện sâu sắc sự gắn bó giữa cộng đồng và mảnh đất này.
- **Sau:** Ngôi chùa sơn ba màu lam, lục và vàng, tượng trưng cho hoa súng và vịnh biển địa phương.

### 4. Giọng quảng cáo và tụng ca

- **Soi:** nằm giữa lòng, ẩn mình, tọa lạc tại, đẹp như tranh vẽ, non nước hữu tình, thiên đường, điểm đến không thể bỏ qua, đậm đà bản sắc, viên ngọc quý, vươn mình mạnh mẽ, đầy sức sống, thay đổi cuộc chơi, phá đảo
- **Vì sao:** Khi giới thiệu một nơi chốn, một doanh nghiệp hay một sản phẩm, mô hình gần như luôn trượt sang giọng tờ rơi du lịch và chồng nhiều tính từ khen liền nhau.
- **Trước:** Nằm ẩn mình giữa núi đồi hữu tình, homestay của gia đình anh Páo là thiên đường đậm đà bản sắc, điểm đến không thể bỏ qua khi lên Hà Giang.
- **Sau:** Homestay của gia đình anh Páo nằm giữa vùng đồi núi ở Hà Giang.

### 5. Nguồn mơ hồ

- **Soi:** các chuyên gia cho rằng, nhiều nghiên cứu chỉ ra, giới quan sát nhận định, người ta gọi, nhiều nhà nghiên cứu cho, vẫn còn người bàn khác, theo thông lệ quốc tế, nghiên cứu cho thấy (không ghi nguồn)
- **Vì sao:** Mô hình treo nhận định lên một tập thể không tên. Có nguồn thật thì ghi tên nguồn; không ghi được tên thì bỏ câu chứ đừng trang trí. Nói rõ một giới hạn có thật ("sử gia chưa tìm thấy", "vẫn là giả thuyết") thì không phải nguồn mơ hồ.
- **Trước:** Học giả An Chi cho là cách gọi này đi theo tiếng Bồ; chuyện này vẫn còn người bàn khác.
- **Sau:** Học giả An Chi cho là cách gọi này đi theo tiếng Bồ. Một bài trên trieuxuan.vn thì cho rằng mình mượn chữ 主日 (Chủ nhật) của người Công giáo Trung Hoa. (Cặp câu thật trong caption video "Tuần 7 ngày" của kênh Thân Tâm Tuệ. Ý của bài trieuxuan.vn lấy từ tệp nguồn nghiên cứu đi kèm video, không có trong caption cũ; khi sửa, người viết thêm trieuxuan.vn vào dòng Nguồn. Quy tắc 3 cho phép thêm chi tiết như vậy vì nó có nguồn.)

### 6. Khoe danh tiếng

- **Soi:** từng xuất hiện trên nhiều đầu báo lớn, được nhiều cơ quan báo chí uy tín đưa tin, sở hữu hơn X người theo dõi, có sức ảnh hưởng lớn, nhiều lần được mời phát biểu, hàng đầu Việt Nam, số 1 thị trường
- **Vì sao:** Mô hình kể tên báo và đếm người theo dõi để chứng minh tầm ảnh hưởng, nhưng không cho người đọc ngữ cảnh nào. Nếu bản gốc có ngữ cảnh (trích về chuyện gì, năm nào) thì đưa ngữ cảnh đó vào; nếu không có thì giữ tên và số, bỏ lời tâng.
- **Trước:** Quan điểm của chị từng được VTV, VnExpress, Tuổi Trẻ cùng nhiều cơ quan báo chí uy tín trích dẫn, và chị sở hữu hơn 500.000 người theo dõi.
- **Sau:** VTV, VnExpress và Tuổi Trẻ từng trích ý kiến của chị. Chị có hơn 500.000 người theo dõi.

### 7. Khuôn "thách thức và triển vọng"

- **Soi:** Thách thức và triển vọng, Cơ hội và thách thức đan xen, Dù còn nhiều khó khăn, chặng đường phía trước còn dài, tiềm năng to lớn, hứa hẹn, chắc chắn sẽ, trong tương lai không xa
- **Vì sao:** Bài dài nào cũng có một mục công thức: kể vài khó khăn chung chung, rồi dùng "chắc chắn sẽ" để quay về giọng lạc quan.
- **Trước:** Dù còn đối mặt với nhiều thách thức như kẹt xe và ngập nước, với lợi thế về vị trí, thành phố chắc chắn sẽ tiếp tục phát triển mạnh mẽ trong tương lai.
- **Sau:** Thành phố có vị trí thuận lợi, nhưng vẫn bị kẹt xe và ngập nước.

### 8. Kết bài rút bài học

- **Soi:** Tóm lại, Nhìn chung, Có thể thấy, Hãy nhớ rằng, Tương lai đang ở phía trước, Hãy cùng chờ đón, hứa hẹn một tương lai tươi sáng; câu cuối dạy người đọc ("Trước khi..., hãy..."); câu hỏi kết quay về bài học
- **Vì sao:** Đoạn kết rời khỏi nội dung, trao cho người đọc một bài học hay lời chúc gắn vào bài nào cũng được. Nếu câu cuối đem sang một bài cùng loại khác vẫn hợp thì đó là dấu vết AI. Cách sửa là dừng ở sự việc cụ thể cuối cùng. Câu hỏi kết vẫn giữ được nếu nó hỏi về một việc cụ thể người đọc đã thấy, đã làm hoặc sắp chọn.
- **Trước:** Ánh sao lại thành chấm nhọn. Trước khi tin một con số, kiểm lại cái thước cho ra con số đó. Còn bạn, có cây thước nào, cái cân hay cái máy đo, mà bạn tin mỗi ngày nhưng chưa từng kiểm lại không?
- **Sau:** Ánh sao lại thành chấm nhọn. Nhà bạn có cái cân hay cái máy đo nào ngày nào cũng tin mà chưa từng kiểm lại không? (Cặp câu thật trong caption video về kính Hubble của kênh Thân Tâm Tuệ. Câu bài học bị bỏ vì câu hỏi kết đã mang ý "kiểm lại cái đo trước khi tin". Câu hỏi được giữ vì nó hỏi về đồ vật cụ thể trong nhà người đọc, và bộ ba "cây thước, cái cân, cái máy đo" được rút còn hai.)

## Hai. Mẫu từ ngữ và câu

### 9. Từ vựng AI và ẩn dụ mòn

- **Soi:** nâng tầm, kiến tạo, khai phá, chìa khóa, bệ phóng, đòn bẩy, lan tỏa, hệ sinh thái, hành trình (nghĩa bóng), bức tranh toàn cảnh, giá trị cốt lõi, giải pháp toàn diện, tối ưu hóa, đột phá, thay đổi cuộc chơi, cách mạng hóa, vô vàn, vô cùng quan trọng
- **Vì sao:** Những từ này không gắn với một hành động cụ thể nào nên hợp với mọi chủ đề. Một từ đứng lẻ thì chưa sao, nhưng đi thành cụm là dấu hiệu mạnh. Muốn kiểm nhanh thì tìm trong cả bài các chữ "nâng tầm", "kiến tạo", "hệ sinh thái", gặp chữ nào thì hỏi xem cụ thể là làm gì.
- **Trước:** Chúng tôi lấy AI làm đòn bẩy, kiến tạo hệ sinh thái nội dung toàn diện, nâng tầm trải nghiệm cho mọi nhà sáng tạo.
- **Sau:** Chúng tôi dùng AI để làm một sản phẩm cho tất cả những người làm nội dung. (Nếu bản gốc nói sản phẩm làm được việc gì, chẳng hạn lên dàn ý hay đăng bài, thì ghi thẳng việc đó.)

### 10. Từ nối đầu câu dày đặc

- **Soi:** Bên cạnh đó, Ngoài ra, Hơn nữa, Đồng thời, Thêm vào đó, Thứ nhất... Thứ hai..., Trước hết... Cuối cùng, Không những thế, Có thể thấy, Đáng chú ý là, Nghĩa là, Tức là
- **Vì sao:** Tiếng Việt nối ý chủ yếu bằng mạch nội dung, không cần cắm biển chỉ đường ở đầu mỗi câu. "Nghĩa là", "Tức là" đứng đầu câu thường chỉ nhắc lại câu trước. Một chữ "ngoài ra" chưa phải dấu hiệu; ba chữ trở lên trong một đoạn ngắn mới đáng sửa.
- **Trước:** Phòng khám mở cửa cả Chủ nhật. Bên cạnh đó, bệnh nhân có thể đặt lịch qua Zalo. Ngoài ra, phòng khám còn nhận bảo hiểm y tế. Hơn nữa, kết quả xét nghiệm được gửi qua email trong ngày.
- **Sau:** Phòng khám mở cửa cả Chủ nhật, nhận bảo hiểm y tế, cho đặt lịch qua Zalo và gửi kết quả xét nghiệm qua email trong ngày.

### 11. Đối lập giả

- **Soi:** không chỉ là... mà còn là..., không phải X mà là Y, không đơn thuần là..., X là một việc, Y là việc khác, Không phải A. Không phải B. Mà là C., Họ không X. Họ Y., X chứ không Y
- **Vì sao:** Đây là khuôn câu bị người đọc Việt nhận ra nhanh nhất. Vế phủ định dựng lên một ý không ai nói để vế sau nghe sâu hơn, trong khi vế sau thường chỉ là một ý bình thường. Chỉ giữ khuôn này khi vế phủ định sửa một hiểu lầm có thật, hoặc khi hai vế mang hai thông tin khác loại; một bài giữ tối đa một lần. Khi bỏ khuôn "không chỉ... mà còn" trên hai ý có thật, hãy nối lại bằng "vừa... vừa..." thay vì chặt thành hai câu rời.
- **Trước:** Tôi muốn dừng lại ở chỗ này một chút. Đi tìm thông tin về món hàng là một việc. Chọn món nào đáng nhập là một việc khác. Khi AI trả lời trơn tru, mình dễ tưởng nó vừa tìm giỏi vừa chọn đúng.
- **Sau:** Tìm thông tin về món hàng và chọn món nào đáng nhập là hai việc khác nhau. Khi AI trả lời trơn tru, mình dễ tưởng nó vừa tìm giỏi vừa chọn đúng. (Cặp câu thật trong bài Substack "Giao AI đi tìm, đừng giao AI chọn": bản đã đăng và bản sửa lại.)

### 12. Bộ ba gượng và câu song song

- **Soi:** ba tính từ hay ba danh từ trừu tượng cân nhau ("nhanh chóng, chính xác và hiệu quả", "kiến thức, kỹ năng và tư duy"), ba vế cùng khuôn ("Dev cần..., QA cần..., Ops cần..."), ba động từ cho đủ nhịp ("bạn nói, nó làm, bạn chỉnh")
- **Vì sao:** Mô hình hay gom ý thành bộ ba cho tròn nhịp, dù nội dung không đủ ba ý riêng. Liệt kê ba thứ là chuyện bình thường trong tiếng Việt, nên chỉ sửa khi bộ ba rỗng, khi nó nói lại ý vừa nói, hoặc khi nhiều bộ ba nối nhau. Nguồn thật sự có ba thứ khác nhau thì giữ đủ ba. Đừng đổi ba động từ thành ba từ đồng nghĩa chỉ để né máy quét.
- **Trước:** Bạn nói việc cần làm, nó tự bấm, gõ, cuộn qua các app, đổi ý thì nói chen vào. (...) Bạn nói, nó làm, bạn chen vào chỉnh.
- **Sau:** Bạn nói việc cần làm, nó tự bấm, gõ, cuộn qua các app, đổi ý thì nói chen vào. (Cặp câu thật trong một bài Facebook về Skydive đăng ngày 15/12/2026. Bộ ba "bấm, gõ, cuộn" tả đúng việc máy làm nên được giữ; câu bộ ba ở đoạn gần cuối bài chỉ nói lại câu này nên bị bỏ.)

### 13. Né "là", "có", "ở"

- **Soi:** đóng vai trò là, được xem như là, sở hữu, tự hào sở hữu, mang trong mình, tọa lạc tại, được biết đến như, nằm ở sự
- **Vì sao:** Mô hình né câu đơn giản "X là Y", "X có Z" và vòng qua những cụm từ cồng kềnh. Đây chỉ là dấu hiệu phụ: "đóng vai trò" hay "sở hữu" đứng lẻ vẫn là từ hợp lệ, chỉ nên sửa khi chúng xuất hiện dày đặc.
- **Trước:** Phòng tranh đóng vai trò là không gian trưng bày nghệ thuật đương đại, sở hữu bốn phòng triển lãm độc lập.
- **Sau:** Phòng tranh là nơi trưng bày nghệ thuật đương đại, có bốn phòng triển lãm riêng.

### 14. Đổi từ đồng nghĩa để né lặp

- **Soi:** cùng một đối tượng được gọi bằng nhiều tên trong vài câu: "công ty, doanh nghiệp, đơn vị, tổ chức", "nhân vật chính, người hùng, nhân vật trung tâm", "công cụ, trợ lý, nền tảng, giải pháp"
- **Vì sao:** Mô hình bị phạt khi lặp từ nên cứ vài câu lại đổi tên gọi. Người Việt viết tự nhiên thì lặp tên, dùng đại từ hoặc lược hẳn chủ ngữ. Đổi tên liên tục làm người đọc tưởng đang nói về nhiều đối tượng khác nhau. Thuật ngữ cũng vậy: đã gọi là "cơ sở dữ liệu" thì nửa sau đừng đổi thành "database".
- **Trước:** Nhân vật chính gặp rất nhiều thử thách. Người hùng của chúng ta phải vượt qua vô vàn trở ngại. Cuối cùng, nhân vật trung tâm cũng giành chiến thắng.
- **Sau:** Nhân vật chính phải vượt qua rất nhiều thử thách, và cuối cùng thì thắng.

### 15. Phạm vi giả và liệt kê cho đủ

- **Soi:** từ... đến... nối hai thứ không cùng thang đo ("từ sinh viên đến tổng giám đốc"), từ... đến... rồi đến..., dù là... hay..., bao gồm A, B, C, v.v., trên mọi phương diện, đáp ứng mọi nhu cầu
- **Vì sao:** "Từ X đến Y" chỉ có nghĩa khi X và Y nằm trên cùng một thang đo. Danh sách "bao gồm... v.v." thường chỉ là một từ chung kèm vài từ cùng trường nghĩa, liệt kê cho đủ mà không giúp gì người đọc. Phạm vi có thật theo nghĩa đen thì giữ ("từ 9 giờ đến 11 giờ", "từ cơ bản đến nâng cao").
- **Trước:** Khóa học phù hợp với tất cả mọi người, từ sinh viên đến giám đốc, đáp ứng mọi nhu cầu học tập, bao gồm học trực tuyến, livestream, hỏi đáp cộng đồng, v.v.
- **Sau:** Khóa học có bài giảng trực tuyến, các buổi livestream và nhóm hỏi đáp. (Nếu bản gốc nói khóa học dành cho ai thì ghi đúng nhóm người đó.)

### 16. Bị động và đại từ dịch từ tiếng Anh

- **Soi:** được hoặc bị + động từ + bởi, "Điều này giúp", "Điều này cho thấy" ở đầu câu, ", điều này khiến...", "nó" chỉ sự vật lặp nhiều lần, chuỗi "của... của... của", là một trong những... nhất, những con số biết nói, công cụ cho phép bạn
- **Vì sao:** Đây là cú pháp tiếng Anh còn sót lại sau khi dịch: "be done by" thành "được làm bởi", "This" thành "Điều này", "which" thành ", điều này", "of" thành chuỗi "của". Tiếng Việt thường để người làm đứng đầu câu, hoặc để sự vật đứng đầu câu mà không cần chữ "được" ("kết quả tự lưu"). "Được" mang nghĩa tốt nên "được giảm lương" là sai sắc thái. Câu không có chủ ngữ thì không phải lỗi, vì tiếng Việt vốn hay lược chủ ngữ.
- **Trước:** Hồ sơ được xét duyệt bởi hội đồng tuyển sinh của trường. Tốc độ của trang thanh toán của cửa hàng phụ thuộc vào gói máy chủ, điều này khiến nó thường bị chậm vào giờ khuyến mãi.
- **Sau:** Hội đồng tuyển sinh của trường xét duyệt hồ sơ. Tốc độ trang thanh toán của cửa hàng phụ thuộc vào gói máy chủ, nên vào giờ khuyến mãi trang thường bị chậm.

### 17. Động từ rỗng và danh từ hóa

- **Soi:** tiến hành, thực hiện, tiến hành thực hiện, triển khai thực hiện, đưa ra quyết định, cung cấp sự hỗ trợ, có sự tham gia của, "việc" hay "sự" + động từ, quá trình, công tác, một cách + tính từ ("một cách nhanh chóng", "một cách toàn diện")
- **Vì sao:** Mô hình ghép động từ rỗng với danh từ trừu tượng ở chỗ chỉ cần một động từ. Trong văn bản thông thường, phần lớn chữ "tiến hành", "thực hiện" bỏ đi mà nghĩa không đổi. "Một cách + tính từ" là lối dịch đuôi "-ly" của tiếng Anh. Công văn và văn bản pháp quy dùng những chữ này theo thể thức, xem mục "Đừng sửa nhầm".
- **Trước:** Chúng tôi sẽ tiến hành thực hiện việc phân tích ý kiến của khách hàng một cách kỹ lưỡng, đưa ra những điều chỉnh phù hợp đối với tính năng và giải quyết các tồn đọng một cách triệt để.
- **Sau:** Chúng tôi sẽ phân tích kỹ ý kiến của khách hàng, chỉnh lại tính năng cho phù hợp và giải quyết dứt điểm những việc còn tồn đọng.

### 18. Rào đón chồng chất và chữ lót

- **Soi:** có thể phần nào, dường như có khả năng, về cơ bản, nhìn chung, có thể nói, thực sự, thật sự, phải cân nhắc kỹ, chưa chắc, "Tôi nghĩ" hay "Tôi cho rằng" lặp ở mọi luận điểm
- **Vì sao:** Mô hình chồng hai, ba lớp rào trong một mệnh đề, hoặc đặt "tôi nghĩ" trước mọi nhận định. Nếu có giới hạn thật thì nói thẳng giới hạn đó ("mới thử trên 2 máy", "số liệu tính đến tháng 11"). Chỉ giữ một lớp rào khi nguồn thật sự chưa chắc, và đừng làm câu khẳng định mạnh hơn nguồn.
- **Trước:** (...) mỗi máy còn có thể phình tới 64 GB. Nên chừa 40-60 GB trống, Mac SSD 256 GB phải cân nhắc kỹ.
- **Sau:** (...) mỗi máy còn có thể phình tới 64 GB. Nên chừa 40-60 GB trống. Mac SSD 256 GB phải cân nhắc kỹ, vì một máy ảo phình đủ 64 GB đã chiếm 1/4 ổ. (Cặp câu thật trong một bài Facebook đăng ngày 09/12/2026. Lần sửa đầu xóa hẳn lời khuyên "phải cân nhắc kỹ" và bị người duyệt trả lại vì mất mệnh đề. Bản cuối giữ lời khuyên và thêm một giới hạn tính ra từ hai con số đã có trong bài, 64 GB và 256 GB.)

### 19. Hán-Việt nặng và giọng sách vở sai chỗ

- **Soi:** sử dụng (thay vì dùng), phương tiện di chuyển, nơi cư trú, thân nhân, mua sắm (thay vì mua), tham khảo, đưa ra quyết định, rất mong nhận được sự xem xét, kiến tạo giá trị, khơi nguồn cảm hứng, vươn tầm; cả bài không có một tiểu từ hay chữ thái độ nào dù thể loại là thân mật
- **Vì sao:** Mô hình viết tiếng Việt theo một giọng sách vở đều đều: viết "sử dụng" ở chỗ người ta nói "dùng", và không bao giờ ngạc nhiên, than phiền hay lưỡng lự. Người thật trộn khẩu ngữ khi thể loại cho phép, và thỉnh thoảng có "thì", "mà", "cũng", "chắc", "hóa ra". Trước khi đổi một từ Hán-Việt, cần hỏi xem từ thuần Việt có giữ đúng nghĩa và đúng ngữ vực không. Với văn bách khoa và công văn, đừng đổi.
- **Trước:** Quý khách nên tham khảo kỹ các thông số kỹ thuật của sản phẩm trước khi đưa ra quyết định mua sắm.
- **Sau:** Trước khi mua, nhớ xem kỹ thông số của sản phẩm. (Áp cho một bài blog mua sắm; trên trang thông tin chính thức của cửa hàng thì có thể giữ câu gốc.)

### 20. Chữ đệm dịch: "một", "các", "những", "của bạn"

- **Soi:** "một" trước mọi danh từ (dịch "a" và "an"), "các" hay "những" trước mọi danh từ số nhiều, "của bạn", "của chúng tôi" sau mọi danh từ
- **Vì sao:** Tiếng Anh bắt buộc có mạo từ, số nhiều và sở hữu, còn tiếng Việt thì không. Dịch nguyên những chữ đó sang làm câu dài và lạ tai, dù người đọc đã rõ là ai và bao nhiêu.
- **Trước:** Bạn chỉ cần mở một trình duyệt của bạn, đăng nhập vào một tài khoản của bạn và chọn các mục mà bạn muốn tải về.
- **Sau:** Chỉ cần mở trình duyệt, đăng nhập tài khoản rồi chọn mục muốn tải về.

### 21. Cụm dịch từng chữ từ tiếng Anh

- **Soi:** mở khóa tiềm năng, điều hướng sự phức tạp, trải nghiệm liền mạch, tận dụng sức mạnh của, ở cuối ngày, đặt X lên làm trọng tâm, mang lại tác động có ý nghĩa, ở cấp độ cốt lõi, Hy vọng email này tìm thấy anh khỏe mạnh, đưa X lên một tầm cao mới
- **Vì sao:** Đây là thành ngữ và khuôn câu tiếng Anh dịch từng chữ ("unlock potential", "at the end of the day", "seamless experience"). Người Việt không nói như vậy ngoài đời. Cách sửa là tìm xem câu tiếng Anh gốc muốn nói gì, rồi viết lại ý đó theo cách người Việt nói.
- **Trước:** Hy vọng email này tìm thấy chị khỏe mạnh. Ở cuối ngày, tính năng mới sẽ mở khóa tiềm năng của đội bán hàng và mang lại trải nghiệm liền mạch cho khách.
- **Sau:** Chào chị. Tính năng mới sẽ giúp đội bán hàng làm việc tốt hơn và giúp khách mua hàng thuận tiện hơn. (Nếu bản gốc nói rõ tốt hơn ở chỗ nào thì ghi thẳng chỗ đó.)

### 22. Cặp từ đôi chất đống

- **Soi:** chuyên nghiệp và tận tâm, đa dạng và phong phú, nhanh chóng và hiệu quả, toàn diện và bền vững, rõ ràng và minh bạch, an toàn và tiện lợi, sang trọng và lịch sự, chu đáo và tận tình
- **Vì sao:** Mô hình gắn một cặp tính từ gần nghĩa vào gần như mọi danh từ, nên chữ thứ hai không thêm thông tin gì. Tiếng Việt vốn giàu từ ghép, vì vậy chỉ sửa khi cặp đôi xuất hiện dày đặc hoặc hai chữ trùng nghĩa. Hai chữ chỉ hai tiêu chí khác nhau ("nhanh và rẻ") thì giữ. Công văn có những cặp đã thành thể thức ("chặt chẽ, hiệu quả") thì cũng giữ.
- **Trước:** Nhà hàng có không gian sang trọng và lịch sự, thực đơn đa dạng và phong phú, đội ngũ phục vụ chu đáo và tận tình.
- **Sau:** Nhà hàng bày biện sang trọng, thực đơn nhiều món, nhân viên phục vụ chu đáo.

### 23. Câu cụt vì cắt chữ

- **Soi:** động từ thiếu bổ ngữ kết quả ("không giải quyết vấn đề" thay vì "không giải quyết được vấn đề"), vế "Vì..." thiếu "nên", vế "Nếu..." thiếu "thì" trong câu dài, câu định nghĩa thiếu "là", từ ghép bị cắt còn một tiếng ("rà", "rườm", "bỡ"), cụm danh từ bị cắt gọn kiểu dịch máy ("giữ giỏ" thay vì "giữ giỏ hàng")
- **Vì sao:** Khi bị ép viết ngắn, mô hình cắt luôn cả những chữ mà câu tiếng Việt cần để trọn nghĩa. Câu đọc lên bị hẫng, có khi còn đổi nghĩa: "không tìm chỗ rò" là không chịu tìm, còn "không tìm ra chỗ rò" là đã tìm mà chưa thấy. Vì hai cách viết khác nghĩa, chỉ thêm "được" hay "ra" khi câu gốc cho thấy việc đã được làm; nếu câu gốc không nói rõ thì giữ nguyên chữ và hỏi lại người viết. Lỗi này cũng hay sinh ra khi sửa văn AI quá tay, nên phải soát cả bản sửa.
- **Trước:** Thợ đã dò khắp đường ống máy giặt hai lần mà vẫn không tìm chỗ rò nước. Vì đơn hàng chưa có mã vận đơn, kho giao trễ hai ngày. Thủ tục đổi trả còn rườm khiến khách mua lần đầu bỡ.
- **Sau:** Thợ đã dò khắp đường ống máy giặt hai lần mà vẫn không tìm ra chỗ rò nước. Vì đơn hàng chưa có mã vận đơn nên kho giao trễ hai ngày. Thủ tục đổi trả còn rườm rà khiến khách mua lần đầu bỡ ngỡ.

### 24. Trượt ngôi "bạn" và xưng hô lệch

- **Soi:** bài kể chuyện ở ngôi "tôi" bỗng chuyển sang "bạn" kiểu diễn giả ("Nếu bạn không..., có lẽ bạn chưa hiểu..."), "chúng ta" dùng để kéo đồng thuận giả, "bạn" trong thư gửi sếp hay khách hàng, "anh/chị" rải khắp một bức thư gửi đúng một người
- **Vì sao:** Tiếng Anh chỉ có "you", còn tiếng Việt chọn xưng hô theo quan hệ. Mô hình mặc định dùng "bạn" và hay trượt từ chuyện của mình sang giọng giảng bài kiểu sách self-help. Chọn cách xưng hô hợp với tác giả và người nhận, rồi giữ nó cho cả bài. Đừng đoán tuổi hay giới của người nhận; chưa rõ thì giữ xưng hô gốc hoặc hỏi lại.
- **Trước:** Tuần trước tôi mất gần hai ngày mới tìm ra lỗi đồng bộ đơn hàng. Nếu bạn không đọc log từ đầu, bạn sẽ không bao giờ hiểu hệ thống của bạn đang làm gì.
- **Sau:** Tuần trước tôi mất gần hai ngày mới tìm ra lỗi đồng bộ đơn hàng. Không đọc log từ đầu thì không bao giờ hiểu được hệ thống đang làm gì.

## Ba. Mẫu cấu trúc và nhịp

### 25. Nhịp câu đều tăm tắp

- **Soi:** nhiều câu liền nhau dài xấp xỉ nhau và ngắt phẩy ở cùng một chỗ; đoạn nào cũng 2-3 câu; đoạn nào cũng theo khuôn câu chủ đề, lý lẽ rồi câu tóm; chuỗi câu ngắn cùng khuôn ("Một việc thôi. Đủ để bắt đầu.")
- **Vì sao:** Độ dài câu đều nhau là một trong những tín hiệu thống kê mà các máy dò văn AI dựa vào, và đọc lên nghe như không có nhịp thở. Người viết thật có chỗ nói kỹ, chỗ lướt qua, có đoạn chỉ một câu, có câu dài vòng vèo. Nên gộp những đoạn nên gộp, bỏ câu tóm cuối đoạn, và để câu dài với câu ngắn xen nhau. Đừng chèn câu cụt giả (mẫu 28) chỉ để phá nhịp.
- **Trước:** Thuê lao động thời vụ giúp doanh nghiệp giảm chi phí. Một mặt, doanh nghiệp không phải đóng đủ bảo hiểm như với nhân viên chính thức. Mặt khác, doanh nghiệp có thể tăng giảm nhân sự theo nhu cầu. Vì vậy, thuê lao động thời vụ giúp doanh nghiệp kiểm soát chi phí.
- **Sau:** Thuê lao động thời vụ giúp doanh nghiệp đỡ tốn tiền, vì không phải đóng đủ bảo hiểm như với nhân viên chính thức, lại có thể thuê thêm người khi việc nhiều và cho nghỉ bớt khi việc ít.

### 26. Tiêu đề khẩu hiệu và đề mục rập khuôn

- **Soi:** tiêu đề Viết Hoa Mọi Chữ theo kiểu tiếng Anh, tiêu đề khẩu hiệu ("Bí quyết...", "Chìa khóa vàng...", "Đột phá:"), bộ đề mục Hán-Việt đối xứng (Tổng quan, Hiện trạng, Thách thức và cơ hội, Giải pháp, Kết luận), ba tầng đánh số cho ba dòng nội dung, tiêu đề kiểu hỏi đáp báo trước nội dung
- **Vì sao:** Người viết đánh số khi nội dung cần tra cứu, còn mô hình đánh số vì thói quen định dạng. Tiếng Việt chỉ viết hoa chữ đầu của tiêu đề và tên riêng; Title Case là thói quen của tiếng Anh.
- **Trước:** ## Chìa Khóa Vàng: Chiến Lược Đàm Phán Và Hợp Tác Quốc Tế Song Hành
- **Sau:** ## Chiến lược đàm phán và hợp tác quốc tế

### 27. Câu dẫn báo trước và câu lặp tiêu đề

- **Soi:** Hãy cùng tìm hiểu, Cùng khám phá nhé, Bài viết này sẽ giúp bạn, Dưới đây là tất cả những gì bạn cần biết, Không để bạn chờ lâu, Điều quan trọng cần lưu ý là; câu đầu dưới tiêu đề nhắc lại chính tiêu đề ("Hiệu năng là yếu tố vô cùng quan trọng.")
- **Vì sao:** Văn bản thông báo mình sắp nói gì thay vì nói luôn. Cách sửa là bỏ câu khởi động dưới tiêu đề và vào thẳng nội dung.
- **Trước:** (Dưới tiêu đề "Phí giao hàng") Phí giao hàng là yếu tố vô cùng quan trọng mà khách hàng nào cũng quan tâm. Hãy cùng điểm qua chi tiết. Đơn nội thành dưới 300.000 đồng tính phí 20.000 đồng.
- **Sau:** (Dưới tiêu đề "Phí giao hàng") Đơn nội thành dưới 300.000 đồng tính phí 20.000 đồng.

### 28. Câu chốt một dòng và chuỗi câu cụt

- **Soi:** một câu ngắn đứng riêng thành đoạn để nhắc lại ý trước ("Và đó chính là chìa khóa."); từ ba câu cụt liền nhau trở lên ("Không kế hoạch. Không tiền. Không đường lui."); cụm danh từ kèm lời bình ("Luật chơi cũ, chính thức khép lại."); câu chốt đứng riêng ngay trước đường link cuối bài
- **Vì sao:** Mô hình muốn câu nào cũng đáng chụp màn hình chia sẻ, nên chặt câu để dựng kịch tính. Một câu ngắn thì bình thường, và câu ngắn mang thông tin mới thì nên giữ. Câu chốt chỉ nói lại ý đã có thì bỏ.
- **Trước:** Con bot mở app bấm thử trong đó, máy thật yên. (...) Giờ con bot có máy riêng để bấm, bàn phím về lại tay tôi.
- **Sau:** Con bot mở app bấm thử trong đó, máy thật yên. (Cặp câu thật trong một bài Facebook đăng ngày 09/12/2026. Câu chốt cuối bài nói lại câu ở đoạn 3 nên bị bỏ, và bài dừng ở lời dặn bảo mật.)

### 29. Châm ngôn rỗng

- **Soi:** Suy cho cùng, X là Y của Z; X là tấm gương, mạch máu hay ngôn ngữ của Y; Điểm cuối của X là Y; Câu hỏi hay đáng giá hơn câu trả lời hay; Vấn đề thật sự nằm ở; Bản chất của X là; câu "chưa chắc" tách riêng làm câu chốt ("Quán đông chưa chắc là quán sắp đông thêm.")
- **Vì sao:** Mô hình gói một nhận định bình thường thành câu đáng chia sẻ, hoặc làm như vừa vén màn chỉ ra bản chất, trong khi câu sau chỉ nói lại một ý thường. Câu nghe sâu nhưng không chính xác hơn. Lưu ý rằng gỡ xong bộ ba và đối lập giả chưa có nghĩa là hết châm ngôn, nên phải soát cả bản sửa.
- **Trước:** Câu hỏi hay đáng giá hơn câu trả lời hay. Biết thì rẻ, làm được mới đắt.
- **Sau:** Đặt được câu hỏi đúng thì có ích hơn biết sẵn câu trả lời hay, và người làm được việc thì hiếm hơn người chỉ biết. (Nếu bản gốc có lý do, chẳng hạn câu trả lời giờ tra là ra, thì viết lý do đó vào; không có thì đừng tự thêm.)

### 30. Nhãn báo giọng và dấu hai chấm dọn đường

- **Soi:** Nói thật nhé, Thẳng thắn mà nói, Sự thật là, Nói gọn lại là, Lý do rất đơn giản:, Kết quả:, Bí quyết:, Điều kiện:, Bạn không đọc nhầm đâu, Đúng vậy, Lưu ý quan trọng
- **Vì sao:** Đây là một màn diễn gồm tự hỏi, ngừng kịch tính, giả vờ thẳng thắn rồi lật bài. Những chữ này dùng bình thường trong câu thì không sao; chỉ khi tách riêng làm câu mồi thì mới là dấu hiệu. Dấu hai chấm đặt sau một cụm ngắn cũng dựng sân khấu theo cách tương tự, nên viết lại thành câu có chủ ngữ và vị ngữ.
- **Trước:** Điều kiện: chỉ Mac, gói Pro ngoài EEA, Anh, Thụy Sĩ hoặc Business Premium; Free, Go, Plus không có.
- **Sau:** Skydive chỉ có trên Mac, cho gói Pro ở ngoài EEA, Anh, Thụy Sĩ hoặc gói Business Premium; gói Free, Go, Plus không có. (Cặp câu thật trong bài Facebook về Skydive đăng ngày 15/12/2026.)

### 31. Viết theo thay đổi

- **Soi:** được thêm vào để thay thế, so với bản cũ, lần cập nhật này, trước đây... nay đã, cách cũ có vấn đề nên
- **Vì sao:** Tài liệu và chú thích mã kể "lần này đã đổi gì" thay vì nói "bây giờ nó là gì". Changelog và hướng dẫn nâng cấp vốn để kể chuyện đổi phiên bản, nên không tính vào mẫu này. Lời kể "trước đây... giờ không còn..." chỉ giữ khi chính sự thay đổi là tin.
- **Trước:** Hàm này được thêm vào để thay thế cách cũ là duyệt qua toàn bộ danh sách; giờ nó chỉ đọc những mục đã có chỉ mục.
- **Sau:** Hàm này chỉ đọc những mục đã có chỉ mục.

### 32. Kể quá trình suy nghĩ và tự biện hộ

- **Soi:** Tôi muốn dừng lại ở chỗ này một chút, đo ra thế này, tôi suy ra, Đọc kỹ thì, Sau khi tìm hiểu, mình thấy, Nên tôi đọc kết quả này theo hai chiều, trước hết ta hãy, điều này đúng vì; một mục "giới hạn và nguồn" viết cho người duyệt hơn là cho người đọc
- **Vì sao:** Mô hình kể lại nó đã nghĩ, đã đọc, đã đo thế nào rồi mới tới kết luận, trong khi người đọc chỉ cần điều đang đúng. Hãy tự hỏi: nếu người đọc chỉ có bài trong tay và không biết người viết đã sửa mấy lần, họ có hiểu và kiểm được câu này không? Giới hạn thật của nguồn thì gộp thành một câu đặt cạnh số liệu.
- **Trước:** Máy ảo của tôi đã chạy liền hơn 4 ngày, đo ra thế này. Mỗi máy ảo giữ khoảng 8 GB RAM.
- **Sau:** Máy ảo của tôi đã chạy liền hơn 4 ngày, mỗi máy ảo giữ khoảng 8 GB RAM. (Cặp câu thật trong một bài Facebook đăng ngày 09/12/2026.)

### 33. Câu hỏi tu từ tự trả lời

- **Soi:** Vậy X là gì?, Kết quả thì sao?, Bài học ở đây là gì?, Vì sao lại như vậy?, Bạn đã bao giờ tự hỏi, Bạn có biết rằng; câu hỏi mở bài hay mở đoạn mà chính câu sau trả lời ngay
- **Vì sao:** Đây là câu hỏi gây tò mò giả: người đọc chưa kịp nghĩ thì bài đã trả lời. Cứ nói thẳng điều cần nói. Mục hỏi đáp, bài phỏng vấn thật và câu hỏi thật gửi người nhận thì giữ. Câu mở đầu của video có quy ước riêng của từng kênh nên không tính vào mẫu này.
- **Trước:** Vậy lãi kép là gì? Nghe có vẻ phức tạp, nhưng thật ra rất đơn giản. Lãi kép là tiền lãi của kỳ trước được cộng vào gốc để tính lãi cho kỳ sau.
- **Sau:** Lãi kép là tiền lãi của kỳ trước được cộng vào gốc để tính lãi cho kỳ sau.

### 34. Giải nghĩa chen ngang và định nghĩa kiểu từ điển

- **Soi:** cụm giải nghĩa chen giữa chủ ngữ và vị ngữ ("Lệnh ps, một cách xem..., chỉ báo..."); câu định nghĩa đứng riêng giữa bài ("Token là đơn vị văn bản AI xử lý."); giải thích điều ai cũng biết ("AI (trí tuệ nhân tạo)"); "Nói cách khác", "Điều này có nghĩa là" để nhắc lại câu trước
- **Vì sao:** Câu bị nặng và mang giọng thuyết minh. Giải thích một thuật ngữ khó một lần là đủ, đặt ở đúng chỗ cần, bằng một câu có chủ ngữ và vị ngữ rõ ràng. Nhiều câu định nghĩa trong một bài, hay giải thích lại điều người đọc đã biết, là dấu hiệu của văn AI.
- **Trước:** Lệnh ps, một cách xem app nào tốn bộ nhớ trong Terminal, chỉ báo khoảng 939 MB nên dễ tưởng nhẹ.
- **Sau:** Trong Terminal có lệnh ps để xem app nào tốn bộ nhớ, nhưng lệnh này chỉ báo máy ảo dùng khoảng 939 MB nên dễ tưởng nhẹ. (Cặp câu thật trong một bài Facebook đăng ngày 09/12/2026.)

## Bốn. Mẫu dấu câu và trình bày

### 35. Gạch ngang dài

- **Soi:** ký tự gạch ngang dài (U+2014) và các biến thể U+2015, U+2E3A; gạch vừa (U+2013) dùng để ngắt câu; chuỗi " -- " nối hai vế câu
- **Vì sao:** Bản tiếng Trung chỉ chặn gạch ngang khi bị lạm dụng, vì trong tiếng Trung đó là dấu câu chuẩn. Bản tiếng Việt thì không dùng gạch ngang dài trong văn xuôi: người Việt hiếm khi chèn ý giữa câu bằng gạch dài, nên đây là dấu vết văn AI dễ thấy nhất trong bài tiếng Việt. Thay bằng dấu phẩy, dấu chấm, ngoặc đơn, gạch nối thường có khoảng trắng hai bên, hoặc viết lại câu, nhưng đừng thay bằng dấu hai chấm lật bài (mẫu 30). Ngoại lệ gồm gạch đầu dòng lời thoại trong văn chương, khoảng số (viết bằng gạch nối thường, như 2025-2026) và cờ dòng lệnh trong tài liệu kỹ thuật.
- **Trước:** Chính sách mới — công bố bất ngờ vào tối thứ Sáu — khiến hàng nghìn tài xế công nghệ phải đổi ca.
- **Sau:** Chính sách mới được công bố bất ngờ vào tối thứ Sáu, khiến hàng nghìn tài xế công nghệ phải đổi ca.

### 36. Ngoặc kép rào đón

- **Soi:** ngoặc kép bọc quanh từ thường ("cố gắng", "đam mê", "đồng hành"); từ năm chỗ ngoặc kép trở lên trong một đoạn; trộn ngoặc kép cong với ngoặc kép thẳng
- **Vì sao:** Người viết đặt ngoặc kép có lý do: để trích dẫn, để đánh dấu tên riêng hoặc để mỉa mai. Mô hình thì rải ngoặc kép khắp bài, như để giữ khoảng cách với chính chữ mình dùng.
- **Trước:** Công ty luôn "lắng nghe" khách hàng và "đồng hành" cùng đối tác trên con đường "phát triển".
- **Sau:** Công ty luôn lắng nghe khách hàng và cùng phát triển với đối tác.

### 37. In đậm tràn lan và gạch đầu dòng gắn nhãn

- **Soi:** in đậm hai ba cụm trong mỗi đoạn (kể cả năm và phần trăm); danh sách theo khuôn "nhãn in đậm, dấu hai chấm, câu nhắc lại nhãn" từ ba mục trở lên
- **Vì sao:** Văn bản dựa vào định dạng để làm nổi ý, trong khi câu chữ phải tự làm việc đó. Nếu bỏ phần trước dấu hai chấm mà câu sau vẫn đủ nghĩa thì nhãn đó thừa. Tài liệu kỹ thuật, bảng thông số và mục hỏi đáp dùng nhãn in đậm làm khóa tra cứu thì giữ, miễn là câu sau không lặp chữ của nhãn.
- **Trước:** Ba gạch đầu dòng: "Giao diện: Giao diện mới giúp trải nghiệm người dùng tốt hơn.", "Hiệu năng: Hiệu năng được cải thiện nhờ tối ưu thuật toán.", "Bảo mật: Bảo mật được tăng cường." (mỗi nhãn đều in đậm)
- **Sau:** Bản cập nhật đổi giao diện, tối ưu thuật toán cho chạy nhanh hơn và tăng cường bảo mật.

### 38. Emoji trang trí

- **Soi:** 🚀 💡 ✅ ✨ 👉 đặt ở đầu tiêu đề hay đầu mỗi gạch đầu dòng, mỗi dòng một cái ở vị trí cố định; mũi tên → dùng để trang trí
- **Vì sao:** Emoji đặt đều đặn chỉ để trang trí, không nói lên cảm xúc nào. Người thật dùng emoji lẻ tẻ và tùy hứng. Cặp ❌ và ✅ dùng để so bản trước với bản sau là cách dùng có chức năng, nên giữ được.
- **Trước:** 🚀 Giai đoạn ra mắt: sản phẩm lên kệ vào quý 3. 💡 Điểm mấu chốt: người dùng chuộng thiết kế tối giản.
- **Sau:** Sản phẩm lên kệ vào quý 3. Người dùng chuộng thiết kế tối giản.

### 39. Dấu câu và chính tả theo thói tiếng Anh

- **Soi:** dấu phẩy trước "và" trong danh sách ("A, B, và C"); dấu phẩy ngăn hàng nghìn theo kiểu Anh (75,000) lẫn với kiểu Việt (150.000); số thập phân dùng dấu chấm (12.5%); trộn hai kiểu bỏ dấu ("hòa" và "hoà", "thủy" và "thuỷ"); trộn "kỹ" với "kĩ"
- **Vì sao:** Chữ Quốc ngữ không có chuyện chữ toàn độ rộng và bán độ rộng như tiếng Trung, nhưng có một lỗi cùng loại: văn bản ghép từ nhiều nguồn, hoặc dịch từ tiếng Anh, mang theo thói quen dấu câu và cách viết số của tiếng Anh, rồi bất nhất ngay trong một bài. Chọn một cách viết rồi giữ nó cho cả bài. Bản gốc đã nhất quán theo cách nào thì giữ cách đó.
- **Trước:** Vé người lớn giá 150.000 đồng, vé trẻ em 75,000 đồng, vé nhóm giảm 12.5%. Gói vé gồm vào cổng, xe điện, và bữa trưa. Khu vui chơi hoà nhập nằm cạnh khu thủy cung.
- **Sau:** Vé người lớn giá 150.000 đồng, vé trẻ em 75.000 đồng, vé nhóm giảm 12,5%. Gói vé gồm vào cổng, xe điện và bữa trưa. Khu vui chơi hòa nhập nằm cạnh khu thủy cung.

## Năm. Mẫu rác hội thoại

### 40. Rác chatbot còn sót

- **Soi:** Chắc chắn rồi!, Dạ vâng, dưới đây là..., Dưới đây là bản ... mà bạn yêu cầu, Hy vọng thông tin này hữu ích, Nếu bạn muốn mình chỉnh thêm..., Nếu cần, cứ nhắn mình nhé, Mình có thể giúp gì thêm không?
- **Vì sao:** Câu trả lời trong khung chat bị dán thẳng thành bài, còn nguyên câu mở và câu đuôi của trợ lý. Cách sửa là xóa cả câu. Lời chào và lời kết thư bình thường giữa người với người ("Kính gửi", "Trân trọng", "Có gì anh nhắn em nhé") thì giữ.
- **Trước:** Chắc chắn rồi! Dưới đây là thông báo lịch cúp điện mà bạn yêu cầu. Khu phố 3 cúp điện từ 8 giờ đến 15 giờ ngày 20/12 để thay trạm biến áp. Hy vọng thông tin này hữu ích với bạn!
- **Sau:** Khu phố 3 cúp điện từ 8 giờ đến 15 giờ ngày 20/12 để thay trạm biến áp.

### 41. Nói về giới hạn kiến thức rồi tự đoán

- **Soi:** Tính đến thời điểm cập nhật dữ liệu, Theo hiểu biết của tôi đến năm..., Hiện chưa có nhiều thông tin công khai về, nhiều khả năng, có vẻ là người kín tiếng, ít xuất hiện trước công chúng, có lẽ xuất thân từ
- **Vì sao:** Đây là hai lỗi hay đi đôi. Một là câu miễn trừ về mốc dữ liệu của mô hình còn sót lại. Hai là thừa nhận không có nguồn, rồi ngay câu sau tự đoán một lý lịch nghe hợp lý ("người kín tiếng", "nhiều khả năng xuất thân từ gia đình trung lưu"). Cách sửa là nói rõ điều gì chưa biết, hoặc xóa cả câu. Đừng để phỏng đoán khoác áo dữ kiện.
- **Trước:** Hiện chưa có nhiều thông tin công khai về thời niên thiếu của bà, điều này cho thấy bà là người kín tiếng. Nhiều khả năng bà lớn lên trong một gia đình trung lưu.
- **Sau:** Tài liệu công khai hiện có ghi rất ít về thời niên thiếu của bà. (Cũng có thể bỏ cả đoạn.)

### 42. Giọng nịnh

- **Soi:** Đây là một câu hỏi rất hay, Bạn nói hoàn toàn chính xác, Nhận xét của bạn rất sắc sảo, Quan điểm này rất sâu sắc, Cảm ơn bạn rất nhiều vì đã chỉ ra
- **Vì sao:** Giọng chiều lòng của trợ lý chat lọt vào bài. Xóa những câu này rồi vào thẳng nội dung.
- **Trước:** Đây là một câu hỏi rất hay! Bạn nói hoàn toàn chính xác, đây quả là một chủ đề phức tạp. Yếu tố kinh tế mà bạn nêu ra vô cùng sâu sắc.
- **Sau:** (Bỏ ba câu khen và đi thẳng vào phần phân tích yếu tố kinh tế. Nếu sau lời khen không còn nội dung gì thì bỏ cả đoạn.)

### 43. Mời tương tác và hashtag khuôn mẫu

- **Soi:** Bạn nghĩ sao?, Còn bạn thì sao?, Bạn đã từng gặp chuyện này chưa?, Hãy để lại bình luận bên dưới, Chia sẻ nếu thấy hữu ích, Đừng quên theo dõi trang để..., Đừng bỏ lỡ; dãy hashtag cuối bài (#Career #Leadership #BaiHoc)
- **Vì sao:** Đây là câu hỏi tương tác vạn năng và lời xin like, xin share máy móc. Người thật muốn người đọc lên tiếng thì hỏi về một chuyện cụ thể trong bài. Câu hỏi về điều người đọc đã thấy, đã làm hay sắp chọn thì giữ. Hashtag do kênh hay chiến dịch bắt buộc thì cũng giữ.
- **Trước:** Trên đây là 5 cách quản lý thời gian, hy vọng hữu ích với bạn. Còn bạn, bạn quản lý thời gian như thế nào? Hãy để lại bình luận bên dưới nhé! #QuanLyThoiGian #PhatTrienBanThan #Career
- **Sau:** (Bỏ câu tóm "Trên đây là 5 cách...", câu "hy vọng hữu ích", câu hỏi vạn năng và dãy hashtag; bài dừng ở cách thứ năm. Muốn mời người đọc lên tiếng thì hỏi về một việc cụ thể có trong bài.)

### 44. Ba phải, không chọn

- **Soi:** mỗi cách đều có ưu và nhược điểm riêng, tùy thuộc vào nhiều yếu tố, tùy từng trường hợp, mỗi người một ý, thời gian sẽ trả lời, không có câu trả lời đúng hay sai, Một mặt... mặt khác...
- **Vì sao:** Không chịu chọn là chiến lược an toàn mặc định của mô hình, và sự cân bằng giả đọc lên là biết máy viết. Trong bài quan điểm, nên chọn một bên và đưa lý do. Nếu chuyện thật sự có hai đường thì nêu điều kiện cụ thể để chọn từng đường. Văn bách khoa vốn không bày tỏ quan điểm nên không áp mẫu này.
- **Trước:** Thư viện A nhanh hơn nhưng tài liệu ít, thư viện B chậm hơn nhưng cộng đồng đông. Mỗi lựa chọn đều có ưu và nhược điểm riêng, tùy thuộc vào nhiều yếu tố.
- **Sau:** Cần tốc độ thì chọn thư viện A, nhưng phải chịu cảnh tài liệu ít. Cần cộng đồng đông thì chọn thư viện B, dù chậm hơn.

## Cách nhận diện

### Đừng sửa nhầm

Người thật cũng có thể dính nhiều mẫu ở trên. Trước khi sửa, hãy chắc rằng bạn không đang sửa một câu tiếng Việt bình thường:

- **Lời lẽ chuẩn của công văn, thông cáo báo chí, luận văn.** Các chữ "tiến hành", "thực hiện", "nhằm", "căn cứ" và mục Kết luận theo thể thức là quy ước của những thể loại này, nên đừng coi chúng là bằng chứng văn AI. Thể loại đứng trên danh sách từ.
- **Thành ngữ, tục ngữ, từ láy.** Đó là chất liệu bình thường của tiếng Việt. Chỉ mật độ dày và đối ngẫu gượng mới là dấu hiệu (mẫu 12, 22).
- **Lời thoại có gạch đầu dòng trong văn chương.** Đây là quy ước trình bày, không vi phạm mẫu 35.
- **Từ nối lẻ.** Một chữ "tuy nhiên" hay một chữ "ngoài ra" không phải dấu hiệu; từ ba chữ trở lên trong một đoạn ngắn mới đáng xét (mẫu 10).
- **Câu không chủ ngữ.** "Không cần sửa tệp cấu hình" là câu tiếng Việt chuẩn, vì tiếng Việt vốn hay lược chủ ngữ.
- **Tiếng Anh trong tài liệu nội bộ của dân kỹ thuật.** Các chữ như deploy, commit hay PR là cách nói quen của người trong nghề, đừng dịch sạch.
- **Phương ngữ và tiểu từ vùng miền** ("nghen", "hông", "mô", "răng"). Đó là giọng người viết, cần giữ nguyên.
- **Văn đã qua biên tập kỹ.** Văn của người viết chuyên nghiệp vốn đúng ngữ pháp và nhất quán; văn trơn tru chưa phải dấu hiệu văn AI.
- **Trích dẫn và tên riêng.** Lời trích, tiêu đề, tên riêng và những chữ đang được đem ra bàn (khác với chữ đang được dùng) thì giữ nguyên.

Khi không chắc, nhìn cả cụm thay vì một dấu hiệu lẻ. Một chữ "hành trình" chưa nói lên điều gì. Nhưng một chữ "hành trình", một bộ ba khẩu hiệu, một câu "không chỉ... mà còn" và một đoạn kết "Tóm lại" đứng cùng nhau thì gần như chắc chắn là văn máy.

### Dấu hiệu của người thật (nên giữ)

Khi gặp những dấu hiệu sau, nên nghiêng về phía không sửa, vì sửa quá tay sẽ xóa mất chất người:

- **Chi tiết cụ thể, hiếm, khó bịa,** như một địa chỉ thật, một câu nói lạ tai hay "cái tiệm sửa xe cạnh nhà bà ngoại". Mô hình mài tròn chi tiết, còn người thật thì giữ chúng.
- **Mâu thuẫn và chỗ chưa nghĩ thông,** kiểu "Tôi thấy được, mà không nói được là kẹt ở đâu." Mô hình mặc định đưa ra kết luận gọn gàng.
- **Tiếng lóng có dấu thời gian, phương ngữ, chữ của một nhóm người,** những thứ định vị được năm tháng và cộng đồng của người viết.
- **Khẩu ngữ, tiểu từ và chữ thái độ** như "hóa ra", "chứ bộ", "thôi kệ", "cũng được".
- **Câu dài câu ngắn xen nhau,** có đoạn chỉ một câu, có câu dài vòng vèo.
- **Tự ngắt lời thật,** như "(viết tới đây tôi phân vân, rồi vẫn giữ cách nói cũ)".
- **Văn bản viết trước ngày 30/11/2022,** tức trước khi ChatGPT ra mắt, nên gần như chắc chắn không phải do mô hình ngôn ngữ viết.

### Chống sửa quá tay (giả giọng người cũng là văn AI)

Tự soát bản sửa theo danh sách sau:

- **Đừng bịa trải nghiệm ngôi thứ nhất.** Biến một văn bản trung tính thành "hồi đó tôi..." là hư cấu và vi phạm quy tắc 3. Đây là lỗi nặng nhất.
- **Đừng gò mọi bài về cùng một giọng khẩu ngữ giả.** Bài nào cũng "nói thẳng", "xịn sò", "chuẩn bài" thì bản thân giọng đó đã thành khuôn. Mức khẩu ngữ phải khớp với ngữ vực của bản gốc và giọng tác giả.
- **Đừng cố tình gõ sai chính tả, chèn ký tự ẩn hay tráo ký tự giống nhau để lừa máy dò,** và đừng hứa bài sẽ qua được GPTZero hay Turnitin. Cố tình viết lỗi còn khó coi hơn văn AI.
- **Đừng đổi từ đồng nghĩa để né lặp,** vì chính việc đổi tên liên tục là một dấu hiệu (mẫu 14).
- **Gỡ khuôn xong, đừng để sót tật.** Sau khi bỏ "thứ nhất, thứ hai, thứ ba", hãy kiểm xem bản sửa còn dày châm ngôn (mẫu 29) hay đối lập giả (mẫu 11) không.
- **Cắt gọn nhưng đừng thành câu cụt.** Mỗi câu sau khi cắt vẫn phải trọn nghĩa và giữ những hư từ cần thiết (mẫu 23). Câu vắng chủ ngữ mà tiếng Việt cho phép, như lời dặn hay câu mà ngữ cảnh đã rõ ai làm, thì để nguyên, đừng chèn thêm đại từ.
- **Đừng làm yếu hay làm mạnh mức chắc chắn.** "Vẫn phải hỏi" mà thành "sau đó hỏi" là mất một mệnh đề; "có thể" mà thành "chắc chắn" là thêm dữ kiện.
- **Đoạn căng thẳng hay đoạn hành động vốn nên dùng câu ngắn,** đừng nhồi câu dài vào chỉ để đổi nhịp.
- **Đổi khuôn giữa các bài.** Nếu sửa nhiều bài của cùng một kênh, đừng để bài nào cũng mở bằng "Giả sử..." hay cũng kết bằng một khuôn câu hỏi giống nhau.

## Cách gọi

**Dán văn bản (mặc định).** Người dùng dán văn bản vào cuộc trò chuyện. Chạy đủ quy trình và trả về bản nháp, các điểm tự soát và bản cuối.

**Sửa tệp.** Người dùng chỉ vào một tệp. Đọc tệp, chạy vòng nháp, tự soát và bản cuối ở bên trong, rồi ghi bản cuối đè lên tệp. Chỉ sửa phần văn xuôi; khối mã, frontmatter, dữ liệu và đích của đường link thì giữ nguyên. Trong cuộc trò chuyện chỉ báo một bản tóm tắt ngắn những gì đã sửa, không dán lại toàn văn.

**Nhúng vào việc khác.** Một tác vụ hay một agent khác dùng skill này như một bước trong quy trình lớn hơn, chẳng hạn khi sửa mô tả PR, commit message hay tài liệu. Chạy vòng sửa ở bên trong và chỉ trả về văn bản cuối, không kèm bản nháp, danh sách tự soát hay bản tóm tắt.

## Quy trình

1. Đọc hết bản gốc và đánh dấu những mẫu đã gặp.
2. Lập danh sách mệnh đề của từng đoạn sẽ sửa (quy tắc 2).
3. Viết **bản nháp**. Kiểm xem câu đọc lên có trôi không, độ dài câu có lên xuống không, có dùng "là", "có" cho giản dị không, và ngữ vực có khớp với bản gốc không.
4. Tự hỏi bốn câu và trả lời ngắn: **"Đoạn nào còn lộ văn AI?"**, **"Bản sửa có dữ kiện, tên người, con số hay trải nghiệm nào bản gốc không có không?"**, **"Có mệnh đề nào bị mất, hay mức chắc chắn nào bị đổi không?"** và **"Có rơi vào danh sách chống sửa quá tay không?"** Hơi người bịa ra còn tệ hơn văn AI.
5. Sửa thành **bản cuối** để xử lý những gì vừa tìm thấy, rồi so lại danh sách mệnh đề trước và sau.
6. Kiểm lần cuối bằng cách **đọc thành tiếng**. Nghe như một người bình thường viết cho người đọc thì đạt; nghe như thông cáo, như giáo trình hay như lời bình video truyền cảm hứng thì làm lại.

Nếu có công cụ quét mẫu văn AI tiếng Việt, có thể chạy nó như một lưới an toàn. Điểm số của công cụ không thay được việc đọc, và đừng bẻ câu chỉ để kéo điểm về 0.

Khi dán văn bản, trả về bản nháp, các điểm tự soát và bản cuối (có thể kèm tóm tắt ngắn những chỗ đã sửa). Khi sửa tệp hay nhúng vào việc khác, trả về theo mục "Cách gọi".

## Tham khảo

- Bản tiếng Trung: [jiji262/humanizer-chinese](https://github.com/jiji262/humanizer-chinese). Bản gốc tiếng Anh: [blader/humanizer](https://github.com/blader/humanizer), dựa trên [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing).
- Các skill tiếng Việt theo giấy phép MIT dùng để đối chiếu cách phân loại: [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi), [vn-humanize](https://github.com/andyluu98/vn-humanize), [vietnamizer](https://github.com/finolabs/vietnamizer), [humanizer-vietnam](https://github.com/elderblack/humanizer-vietnam), và bộ danh mục 77 mẫu hợp nhất từ bốn kho này.
- Ví dụ thật lấy từ lần chấm ngày 18/12/2026 trên 25 bài đã đăng (Facebook cá nhân, Substack ThuongTin.Com, kênh video Thân Tâm Tuệ). Bảng đối chiếu đầy đủ và danh sách mệnh đề của từng ví dụ nằm trong thư mục `docs/` của kho mã.

Mô hình ngôn ngữ đoán chữ tiếp theo có xác suất cao nhất, nên câu chữ của nó trôi về cách nói an toàn, hợp với nhiều chỗ. Vì vậy xóa từ sáo chỉ là bước đầu; phần việc còn lại là trả cho bài những chi tiết và nhịp văn riêng mà bản gốc đã có.
