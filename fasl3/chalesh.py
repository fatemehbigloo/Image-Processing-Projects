import cv2
import numpy as np
import os
# output_dir = os.path.dirname(os.path.abspath(__file__))

# img = np.zeros((300, 400, 3), dtype=np.uint8)
# cv2.rectangle(img, (100, 75), (300, 225), (0, 0, 255), -1)
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# resized = cv2.resize(img, (200, 150))
# print("Shape:", resized.shape)

# output_path = os.path.join(output_dir, "exercise1_gray.jpg")

# success = cv2.imwrite(output_path, gray)
# if success:
#     print("تصویر با موفقیت ذخیره شد.")
#     print("مسیر ذخیره:", output_path)
# else:
#     print("خطا در ذخیره تصویر!")
# cv2.imwrite(os.path.join(output_dir, "exercise1_resized.jpg"), resized)
#============================================2=================

# output_dir = os.path.dirname(os.path.abspath(__file__))
# img = np.zeros((250, 250), dtype=np.uint8)
# cv2.rectangle(img, (75, 75), (175, 175), 255, -1)
# noise = np.random.randint(-30, 30, img.shape)
# noisy = np.clip(img.astype(np.int16) + noise, 0, 255)
# noisy = noisy.astype(np.uint8)
# blur = cv2.GaussianBlur(noisy, (5, 5), 0)
# edges = cv2.Canny(blur, 50, 150)
# output_path = os.path.join(output_dir, "exercise2_edges.png")
# success = cv2.imwrite(output_path, edges)
# count = cv2.countNonZero(edges)
# print("تعداد پیکسل های لبه:", count)
# if success:
#     print("تصویر ذخیره شد:", output_path)
# else:
#     print("خطا در ذخیره تصویر!")

#============================3==========================================

# output_dir = os.path.dirname(os.path.abspath(__file__))
# img = np.zeros((400, 400, 3), dtype=np.uint8)
# cv2.rectangle(img, (50, 50), (350, 350), (0, 255, 0), 2)
# cv2.circle(img, (200, 200), 50, (255, 255, 0), -1)
# cv2.putText(img, "Object Detected (98%)",
#             (40, 30),
#             cv2.FONT_HERSHEY_SIMPLEX,
#             0.7,
#             (255, 255, 255),
#             2)
# output_path = os.path.join(output_dir, "exercise3_annotated.jpg")
# success = cv2.imwrite(output_path, img)
# if success:
#     print("تصویر با موفقیت ذخیره شد.")
#     print("مسیر:", output_path)
# else:
#     print("خطا در ذخیره تصویر!")
# cv2.imshow("Annotated Image", img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
