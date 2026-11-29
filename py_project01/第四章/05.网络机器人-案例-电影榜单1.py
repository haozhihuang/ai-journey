import requests
import csv
from lxml import html

# 常量
TMDB_BASE_URL = 'https://www.themoviedb.org'
TMDB_TOP_URL = 'https://www.themoviedb.org/movie/top-rated'

# 保存电影数据，保存到csv文件
def save_all_movies(all_movies):
    pass

# 获取电影详情
def get_movie_info(movie_info_url):
    pass

# 主函数，定义核心逻辑

def main():
    # 1.发送请求，获取高分电影榜单数据
    response = requests.get(TMDB_TOP_URL, timeout=60)
    # 2.解析数据，获取电影列表
    document = html.fromstring(response.text)
    movie_list = document.xpath('/html/body/div[2]/main/section/div/div/div/div[3]/div[2]/div/section/div/div/div[1]/div/div[@class="w-full overflow-hidden rounded-xl border border-line bg-surface-card shadow-sm transition-colors hover:border-line-strong"]')

    # 3.遍历电影列表，获取电影详情
    all_movies = []
    for movie in movie_list:
        movie_urls = movie.xpath('./div/div/a/@href')
        if movie_urls:
            # 电影详情URL
            movie_info_url = TMDB_BASE_URL + movie_urls[0]
            # 发送请求，获取电影详情数据
            movie_info = get_movie_info(movie_info_url)

    # 4.保存数据，保存为csv文件
    save_all_movies(all_movies)



if __name__ == '__main__':
    main()
