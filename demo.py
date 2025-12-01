import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(1000)

# Thiết lập phong cách hiển thị của 1 sơ đồ
sns.set_theme(style='whitegrid')

# Tạo ra 1 dữ liệu mẫu
# dataSource = sns.load_dataset("tips")

iris = sns.load_dataset("iris")
titanic = sns.load_dataset("titanic")
tips = sns.load_dataset('tips')
# Tạo ra 1 fig và ax
plt.figure(figsize=(8, 6))

# Hisplot
# sns.histplot(
#     data=iris,
#     x="sepal_length", # Phân tách màu sắc
#     bins=20,  # Chỉ định số lương khoảng
#     hue="species",
#     multiple="stack" # Phân tách màu sắc giữa các cột trong biểu đồ
# )

# Kdeplot
# sns.kdeplot(
#     data=iris,
#     x="sepal_length",
#     # bin=20,
#     hue="species"
# )

# Displot
# sns.displot(
#     data=titanic,
#     x="age",
#     y="fare"
# )

# sns.scatterplot(
#     data=tips,
#     x="total_bill",
#     y="tip",
#     hue="sex",
#     size="size",
#     style="smoker"
# )

fmri = sns.load_dataset("fmri")
# Lineplot
sns.lineplot(
    data=fmri,
    x="timepoint",
    y="signal",
    hue="region",
    style="event"
)

# Đặt tiêu đề và nhãn cho biểu đồ
plt.title("Tiêu đề của biểu đồ")
plt.xlabel("Trục x")
plt.ylabel("Trục y")

# Hiển thị
plt.show()

