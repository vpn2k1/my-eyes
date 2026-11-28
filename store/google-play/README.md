# Bộ nội dung Google Play — My Eyes

Nội dung sao chép vào Play Console: `vi-VN/listing.md`, `en-US/listing.md`.
Gói Android: `vpn.digital.myeyes`. Giữ nguyên ID và khóa ký khi cập nhật ứng dụng đã phát hành. Version hiện tại lấy từ pubspec.yaml; nếu mã này đã được tải lên Play, cần tăng build number trước khi build lại.

## Hình ảnh

- `graphics/icon-512.png`: icon store, PNG 512 × 512, nền kín.
- `graphics/feature-graphic.png`: banner 1024 × 500.
- Cần bổ sung ít nhất 2 ảnh chụp giao diện thật từ thiết bị: trang chủ, mô phỏng, so sánh; không dùng hình dựng thay ảnh chụp. Chụp bản không chứa thông tin cá nhân.

## Thông tin cần chủ tài khoản hoàn thiện

- Email hỗ trợ, tên nhà phát triển, quốc gia và các thông tin xác minh tài khoản.
- URL công khai cho chính sách quyền riêng tư. Bản nháp ở `store/legal/privacy-policy.md` (kèm `terms-of-use.md`); thay các mục trong ngoặc trước khi công bố và bổ sung đường dẫn truy cập trong app.
- Danh mục đề xuất: Giáo dục. Hoàn thành bảng phân loại nội dung theo chức năng thực tế; không tự gán mức tuổi.
- App access: không cần tài khoản đăng nhập. Có quảng cáo banner Google AdMob: khai Ads = Yes, khai Advertising ID (quyền AD_ID), không bật Families/nhắm trẻ em.
- Hoàn thành Health apps declaration theo chức năng nhận biết màu thực tế. Không quảng bá như công cụ chẩn đoán.
- Data safety: ảnh/camera được xử lý cục bộ; không có endpoint tải ảnh trong luồng đã kiểm tra. App lưu lựa chọn ngôn ngữ/giao diện trên thiết bị. AdMob thu thập Advertising ID và dữ liệu thiết bị/sử dụng cho mục đích quảng cáo (chia sẻ với bên thứ ba). Upgrader có thể kết nối Google Play để kiểm tra phiên bản; liên kết tài liệu mở website ngoài. Kiểm tra SDK và bản phát hành thực tế trước khi xác nhận biểu mẫu, không suy ra “không thu thập” chỉ từ xử lý ảnh cục bộ.
- Build bằng Flutter chuẩn trong lần bàn giao này; không phải bản Shorebird release.
- Cài và thử bản phát hành qua internal testing: camera, quyền bị từ chối, chọn ảnh, splash Android 12+, icon hình tròn và themed icon. Không tự động gửi duyệt/phát hành.

## Nguồn yêu cầu

Đối chiếu ngày 2026-11-28:
- https://support.google.com/googleplay/android-developer/answer/9866151?hl=en
- https://support.google.com/googleplay/android-developer/answer/9859152?hl=en
- https://support.google.com/googleplay/android-developer/answer/10144311?hl=en
- https://support.google.com/googleplay/android-developer/answer/14738291?hl=en
