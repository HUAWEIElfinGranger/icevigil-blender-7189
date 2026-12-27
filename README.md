# 冰环守望 · IceVigil

雪岭祭台上，法师 Sila 举起权杖。冰龙从杖尖凝结，绕过祭台，爬升到法师上空，随即俯冲击碎冰面。

[观看 12 秒成片](IceVigil/07_output/IceVigil.mp4) · [下载 Blender 工程](IceVigil/01_project/IceVigil.blend) · [操作说明](IceVigil/README.md) · [技能与特效](IceVigil/effects.md)

![第三镜的首帧、中间帧和尾帧](IceVigil/08_preview/SH03-contact.png)

### 逐镜查看

| 镜头与预览 | 帧段 | 看点 |
| --- | --- | --- |
| [01 召唤](IceVigil/08_preview/SH01.mp4) | 1–72 | 杖尖发光，符阵展开，龙首显形 |
| [02 环绕](IceVigil/08_preview/SH02.mp4) | 73–144 | 镜头绕向祭台另一侧，龙尾随龙身扫过 |
| [03 追踪](IceVigil/08_preview/SH03.mp4) | 145–216 | 金角和鳞片掠过镜头，龙首抬起转向 |
| [04 破冰](IceVigil/08_preview/SH04.mp4) | 217–288 | 冰龙急降，晶簇、碎片与冲击环向外扩散 |

### 获取完整工程

使用 **Code → Download ZIP** 下载并完整解压。进入 `IceVigil`，其中的 327 个文件包括同一时间轴下的四个镜头、全部 288 张 16 位 PNG、无声 H.264 成片、逐镜小样、授权和清单。工程采用 Blender 5.0.0，Cycles 渲染，1024 × 576，24 fps。打开主工程后切到相机视图，在第 44、102、171 和 233 帧检查施法、盘旋、追踪和俯冲。

在解压所得的仓库根目录运行以下两条命令。第一条使用 Python 3.9 或更新版本核对文件与帧序列，第二条使用 Blender 5.0.0 验证骨骼、蒙皮、施法挂点、驱动、龙首轨迹和镜头。两项检查均在本地运行。

```sh
python -I -B IceVigil/check_files.py
blender -b -t 6 --factory-startup --disable-autoexec --python-exit-code 1 -P verify_scene.py
```

[分镜表](IceVigil/shotlist.csv) · [工程清单](IceVigil/manifest.json) · [创作与授权附件](IceVigil/rights.md) · [文件校验值](IceVigil/SHA256SUMS.txt)

### English quick start

Download and extract the full repository. Play [the silent film](IceVigil/07_output/IceVigil.mp4) or open [the scene](IceVigil/01_project/IceVigil.blend) in Blender 5.0.0. The four cameras switch at frames 1, 73, 145 and 217. Inspect the **Spell.Cues** custom properties to retime the charge, seal, dragon, impact and rim light. The project uses native animation, geometry nodes and materials. Run the two commands above from the repository root to verify the files and motion. See [the rights statement](IceVigil/rights.md) for the agreed scope of use.
