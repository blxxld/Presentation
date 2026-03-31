import requests
import os

# 图片URL列表
image_urls = [
    # 古典经典页面图片
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=high%20quality%20black%20and%20white%20silhouette%20of%20two%20people%20standing%20together%20romantic%20couple&image_size=landscape_4_3",
    # 数字亲密页面图片
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=high%20quality%20black%20and%20white%20silhouette%20of%20two%20people%20dancing%20elegantly&image_size=landscape_4_3",
    # 超越浪漫页面图片
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=high%20quality%20black%20and%20white%20silhouette%20of%20two%20people%20facing%20each%20other%20deep%20conversation&image_size=landscape_4_3",
    # 黑白剪影页面图片
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=high%20quality%20black%20and%20white%20silhouette%20of%20two%20people%20standing%20together%20romantic%20couple&image_size=landscape_4_3",
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=high%20quality%20black%20and%20white%20silhouette%20of%20two%20people%20dancing%20elegantly&image_size=landscape_4_3",
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=high%20quality%20black%20and%20white%20silhouette%20of%20two%20people%20facing%20each%20other%20deep%20conversation&image_size=landscape_4_3"
]

# 图片文件名
image_names = [
    "classical_silhouette.jpg",
    "digital_silhouette.jpg",
    "beyond_silhouette.jpg",
    "silhouette1.jpg",
    "silhouette2.jpg",
    "silhouette3.jpg"
]

# 下载图片
for url, name in zip(image_urls, image_names):
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        with open(os.path.join('images', name), 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"下载成功: {name}")
    except Exception as e:
        print(f"下载失败: {name}, 错误: {e}")

print("所有图片下载完成！")
