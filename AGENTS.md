# AGENTS.md

Hướng dẫn cho các agent lập trình (Claude Code, Codex, Warp và các agent khác) khi làm việc trong kho này.

## Kho này là gì

Đây là một skill cho agent viết hoàn toàn bằng Markdown, fork từ [jiji262/humanizer-chinese](https://github.com/jiji262/humanizer-chinese) (bản tiếng Trung của [blader/humanizer](https://github.com/blader/humanizer)) và được Việt hóa để gỡ dấu vết văn AI trong văn bản **tiếng Việt**. Sản phẩm chạy thật là `SKILL.md`: agent đọc phần frontmatter YAML và lời dặn biên tập trong đó. Kho không có bước build. Câu chữ trong kho không nên ngầm giới hạn skill vào một hay hai môi trường agent cụ thể.

## Các tệp chính

- `SKILL.md` là chính skill, viết bằng tiếng Việt. Tệp gồm frontmatter YAML dùng được ở nhiều nơi (`name`, `description`, `license`, `metadata.version`), sau đó là danh sách mẫu đánh số kèm ví dụ trước và sau. **Đây là nguồn chuẩn.**
- `README.md` dành cho người đọc: cách cài, cách dùng, chỗ khác với bản tiếng Trung, bảng tóm tắt các mẫu và lịch sử phiên bản.
- `docs/ghi-chu-chuyen-doi.md` ghi quyết định giữ hay bỏ cho từng mẫu trong 36 mẫu tiếng Trung, danh sách 9 mẫu tiếng Việt mới và nguồn đã đối chiếu.
- `docs/menh-de-vi-du.md` ghi danh sách mệnh đề trước và sau của từng ví dụ trong `SKILL.md`.
- `.claude-plugin/plugin.json` là manifest plugin Claude Code, không bắt buộc.
- `.claude-plugin/marketplace.json` khai báo marketplace một kho, để lệnh `/plugin marketplace add ethan88dev/humanizer-vn` chạy được.
- `scripts/validate-package.py` kiểm tra gói và độ đồng bộ, không cần thư viện ngoài; script này chạy cả trên máy và trong CI.

## Cam kết bảo trì

`SKILL.md`, `README.md` và hai tệp trong `docs/` phải luôn khớp nhau. Khi đổi hành vi hay nội dung:

- **Mẫu:** skill hiện có **44 mẫu đánh số** (`PATTERN_COUNT` trong `scripts/validate-package.py`). Nếu thêm, bớt hay đánh số lại mẫu nào, hãy sửa trong cùng một thay đổi: bảng mẫu trong README, `PATTERN_COUNT`, mọi chỗ dẫn chiếu số mẫu, bảng chuyển đổi và danh sách mệnh đề. Chỉ đánh số lại khi thật sự cần.
- **Ví dụ:** mỗi ví dụ mới hay ví dụ được sửa phải có danh sách mệnh đề trước và sau trong `docs/menh-de-vi-du.md`. Bản "sau" phải giữ đủ mệnh đề của bản "trước", trừ lời tô vẽ, ý lặp và lời dẫn, và lý do bỏ phải được ghi lại. Bản "sau" không được có dữ kiện mà bản "trước" không có.
- **Phiên bản:** frontmatter của `SKILL.md` ghi phiên bản ở `metadata.version`, README có mục "Lịch sử phiên bản", và `.claude-plugin/plugin.json` có trường `version`. Ba chỗ này phải tăng cùng lúc. Giữ phiên bản dưới `metadata`, vì khóa `version` ở cấp cao nhất không dùng được trên mọi nền tảng Agent Skills. (`marketplace.json` cố ý không ghi phiên bản, để `plugin.json` là nguồn chuẩn.)
- **Tương thích:** câu chữ hướng dẫn cài và dùng phải trung lập với môi trường agent. Skill phải chạy được ở bất kỳ môi trường nào đọc được skill dạng Markdown.
- **Kiểm tra:** chạy `python3 scripts/validate-package.py`, `npx skills add . --list` và `claude plugin validate .` trước khi phát hành.
- **Sửa lỗi khó thấy:** nếu bạn đổi lời dặn để xử lý một kiểu hỏng khó (một lỗi sửa sai lặp lại, một lần giọng văn bị lệch bất ngờ), hãy thêm một ghi chú ngắn vào lịch sử phiên bản trong README, nói rõ đã sửa gì và vì sao.

## Sửa SKILL.md

- Giữ frontmatter YAML hợp lệ, đúng định dạng và thụt lề.
- Phần lời dặn bên dưới frontmatter chính là sản phẩm. Hãy sửa nó như sửa một văn bản hướng dẫn cẩn thận chứ không như sửa mã.
- Văn xuôi trong `SKILL.md`, README và `docs/` phải là câu tiếng Việt trọn nghĩa, không cụt (câu vắng chủ ngữ mà tiếng Việt cho phép vẫn hợp lệ), đọc thành tiếng nghe như người Việt viết. Chỉ dòng "Soi" (danh sách từ cần soi) và dòng "Trước" (ví dụ cố ý chứa lỗi) được phép chứa mẫu văn AI.
- Bản tiếng Việt cố ý khác bản tiếng Trung ở một số chỗ, nên đừng chép ngược luật từ bản tiếng Trung hay bản tiếng Anh sang một cách máy móc. Những chỗ khác có chủ đích: không dùng gạch ngang dài trong văn xuôi (mẫu 35); mẫu chữ toàn độ rộng và bán độ rộng bị bỏ và được thay bằng mẫu dấu câu, chính tả theo thói tiếng Anh (mẫu 39); câu không chủ ngữ là tiếng Việt chuẩn, đừng sửa nó như lỗi bị động (mẫu 16).
- Luật không bịa (quy tắc 3) cấm hẳn việc bịa trải nghiệm ngôi thứ nhất, và quy tắc giữ đủ mệnh đề (quy tắc 2) cấm làm mất hay làm yếu mệnh đề khi sửa. Đây là hai kiểu hỏng hay gặp nhất khi gỡ văn AI tiếng Việt, nên hãy giữ chữ của hai quy tắc này ở mức mạnh.
- **Nguồn của danh sách từ:** các dòng "Soi" là tập con chọn lọc, cố ý không đầy đủ, được đối chiếu với danh mục 77 mẫu tiếng Việt hợp nhất từ bốn kho MIT (viet-nhu-nguoi, vn-humanize, vietnamizer, humanizer-vietnam) và với danh sách từ sáo của đội biên tập. Kho này không có công cụ quét văn bản nên không chứa tệp từ điển JSON nào, và cũng không nên thêm. Khi thêm từ mới, hãy ghi nguồn của nó vào `docs/ghi-chu-chuyen-doi.md`.
