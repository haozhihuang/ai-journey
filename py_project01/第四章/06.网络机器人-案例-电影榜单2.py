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
    # 1.发送请求，获取电影详情数据
    movie_response = requests.get(movie_info_url, timeout=60)


    # 2.解析数据，获取电影详情
    movie_doc = html.fromstring(movie_response.text)

    movie_names = movie_doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/h2/a/text()') # 电影名称
    movie_years = movie_doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/h2/span/text()') #上映年份
    movie_dates = movie_doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/div/span[2]/text()') #上映时间
    movie_tags = movie_doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/div/span[3]/a/text()') #类型
    movie_times = movie_doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/div/span[4]/text()') #时长
    movie_scores = movie_doc.xpath('//*[@id="consensus_pill"]/div/div[1]/div/div/@data-percent') #评分
    movie_languages = movie_doc.xpath('//*[@id="media_v4"]/div/div/div[2]/div/section/div[1]/div/section[1]/p[3]/text()') #语言
    movie_directors = movie_doc.xpath('//*[@id="featured_crew"]/li[1]/p[1]/a/text()') #导演
    movie_authors = movie_doc.xpath('//*[@id="featured_crew"]/li[2]/p[1]/a/text()') #作者
    movie_slogans = movie_doc.xpath('//*[@id="original_header"]/div[2]/section/div[3]/h3[1]/text()') #宣传语
    movie_descriptions = movie_doc.xpath('//*[@id="original_header"]/div[2]/section/div[3]/h3[1]/text()') #简介

    # 3.返回电影详情
    movie_info = {
        "电影名" : movie_names[0].strip() if movie_names else '',
        "上映年份" : movie_years[0].strip() if movie_years else '',
        "上映时间" : movie_dates[0].strip() if movie_dates else '',
        "类型" : ",".join(movie_tags),
        "时长" : movie_times[0].strip() if movie_times else '',
        "评分" : movie_scores[0].strip() if movie_scores else '',
        "语言" : movie_languages[0].strip() if movie_languages else '',
        "导演" : ",".join(movie_directors),
        "作者" : ",".join(movie_authors),
        "宣传语" : movie_slogans[0].strip() if movie_slogans else '',
        "简介" : movie_descriptions[0].strip() if movie_descriptions else ''
    }
    print(movie_info)
    return movie_info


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
