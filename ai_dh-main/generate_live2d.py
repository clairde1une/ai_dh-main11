# 读取模板文件
with open('dist/assets/live2d_core/live2d_js_part1', 'r', encoding='utf-8') as f:
    part1 = f.read()
with open('dist/assets/live2d_core/live2d_js_part2', 'r', encoding='utf-8') as f:
    part2 = f.read()
with open('dist/assets/live2d_core/live2d_js_part3', 'r', encoding='utf-8') as f:
    part3 = f.read()
with open('dist/assets/live2d_core/live2d_js_part4', 'r', encoding='utf-8') as f:
    part4 = f.read()
with open('dist/assets/live2d_core/live2d_js_part5', 'r', encoding='utf-8') as f:
    part5 = f.read()

model_path = 'miku_pro_jp/runtime/miku_sample_t04.model3.json'
x = '625'
y = '0'
scale = '50'

live2d_js = part1 + model_path + part2 + x + part3 + y + part4 + scale + part5

with open('dist/assets/live2d.js', 'w', encoding='utf-8') as f:
    f.write(live2d_js)

print('✅ live2d.js 已生成 - 纵坐标:100, 大小:50')
