# 冰环守望　/　IceVigil 1.0

雪岭祭坛上，冰法师 Sila 举杖，杖尖环带点亮地面符阵。一条长有金角的冰龙从法杖上方升起，绕行后俯冲，在冰台上激起一圈冰晶和碎屑。。无声动画，12 秒，24 fps，1024 × 576，288 帧，4 段连续运镜。先看 07_output/IceVigil.mp4。08_preview 内每镜有首、中、尾帧联系表、从图序列原样复制的核对图和单独小样。

## 检查动作

第 44 帧在 Socket.Cast 检查蓄能，66 帧看龙首显形，102 帧查看盘旋全景，171 帧可查看金角与鳞片。第 209 帧龙首中心高 6.191 米，第 239 帧到 0.747 米。随后冰龙缩隐，244–262 帧看冰刺与碎屑。具体触发与改法见 effects.md。

## 在 Blender 5.0.0 中修改

打开 01_project/IceVigil.blend，数字键盘 0 切入相机，Home 查看全部时间范围。每个 SH 标记都绑定对应相机。通过 CHR 集合找到角色骨架，进入姿态模式，选中 Chest、Face、Palm 或各肢体骨，在动作编辑器修改相应帧。角色披风采用三组权重蒙皮，其余分件绑定，技能由关键帧、原生驱动和节点共同控制。道具父对象及各台相机也可直接调整。采用米制，单位比例 1，Cycles 上限 24 样本，OpenImageDenoise，AgX / Medium High Contrast。

## 核对和重渲

在根目录执行以下命令。第一条逐项校验，第二条分别取每镜一帧到 review，第三条按相机标记分目录批渲。批渲跳过已有文件，重做全片时请先复制工程与 render.py 至新目录。可将 cpu 换为 gpu 使用 NVIDIA OptiX。

    python check_files.py
    blender -b -t 6 --factory-startup --disable-autoexec --python-exit-code 1 -P render.py -- IceVigil sample 44 102 171 233 cpu
    blender -b -t 6 --factory-startup --disable-autoexec --python-exit-code 1 -P render.py -- IceVigil 1 288 cpu

手动单帧输出的默认路径为 //../04_render/SH01/f_。批渲脚本负责切换分镜子目录。不同硬件重渲可有微小像素差。权属及适用范围见 rights.md。
