import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression

# df = pd.read_excel("youtube_data.xlsx")
#
# # İlk 5 sətr
# print("🧱 İlk 5 sətir:")
# print(df.head(), "\n")
#
# # Statistik göstəricilər
# print("📊 Statistik göstəricilər:")
# print(df.describe(), "\n")
#
# # Korrelasiya matrisi
# print("🔗 Korrelasiya:")
# print(df[["Likes", "Comments", "Views"]].corr(), "\n")

#################################
# df = pd.read_excel("youtube_data.xlsx")
#
#
# X = df[["Likes", "Comments"]]
# y = df["Views"]
#
#
# model = LinearRegression()
#
#
# model.fit(X, y)
#
#
# print("a (Likes üçün əmsal):", model.coef_[0])
# print("b (Comments üçün əmsal):", model.coef_[1])
# print("c (Sabit - intercept):", model.intercept_)
###############################################


# df = pd.read_excel("youtube_data.xlsx")
#
#
# X = df["Likes"].values
# y = df["Views"].values
#
#
# m = 0
# b = 0
#
#
# L = 0.00000005
# epochs = 1000
#
#
# errors = []
#
#
# for i in range(epochs):
#     y_pred = m * X + b
#     error = y - y_pred
#     mse = (error ** 2).mean()
#     errors.append(mse)
#
#
#     dm = -2 * np.mean(X * error)
#     db = -2 * np.mean(error)
#
#
#     m = m - L * dm
#     b = b - L * db
#
#     # Hər 100 iterasiyada error-u göstər
#     if i % 100 == 0:
#         print(f"Iteration {i}: Error = {mse:.2f}")
#
# print("\nÖyrənilmiş m və b:")
# print("m =", m)
# print("b =", b)
#
# ################################
# plt.plot(errors)
# plt.xlabel("Iteration")
# plt.ylabel("Mean Squared Error")
# plt.title("Gradient Descent Error Progression")
# plt.show()


##########################################


# df = pd.read_excel("youtube_data.xlsx")
#
#
# X = df[["Likes", "Comments"]]
# y = df["Views"]
# model = LinearRegression()
# model.fit(X, y)
#
#
# likes_input = int(input("Like sayını daxil et: "))
# comments_input = int(input("Comment sayını daxil et: "))
#
#
# views_pred = model.predict(pd.DataFrame([[likes_input, comments_input]], columns=["Likes","Comments"]))
# print(f"Təxmin edilən Views: {int(views_pred[0])}")

###############################################################



#
# df = pd.read_excel("youtube_data.xlsx")
#
#
# X = df[["Likes", "Comments"]]
# y = df["Views"]
#
#
# model = LinearRegression()
# model.fit(X, y)
#
# y_pred = model.predict(X)
#
#
# mae = mean_absolute_error(y, y_pred)
# mse = mean_squared_error(y, y_pred)
# r2 = r2_score(y, y_pred)
#
# print("Mean Absolute Error (MAE):", round(mae,2))
# print("Mean Squared Error (MSE):", round(mse,2))
# print("R² Score:", round(r2,4))
