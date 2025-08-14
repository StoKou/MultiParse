# 多模态解析指标

## 指标
<table style="width: 92%; margin: auto; border-collapse: collapse;">
  <thead>
    <tr>
      <th rowspan="2">Method Type</th>
      <th rowspan="2">Methods</th>
      <th colspan="2">Overall<sup>Edit</sup>↓</th>
      <th colspan="2">Text<sup>Edit</sup>↓</th>
      <th colspan="2">Formula<sup>Edit</sup>↓</th>
      <th colspan="2">Formula<sup>CDM</sup>↑</th>
      <th colspan="2">Table<sup>TEDS</sup>↑</th>
      <th colspan="2">Table<sup>Edit</sup>↓</th>
      <th colspan="2">Read Order<sup>Edit</sup>↓</th>
    </tr>
    <tr>
      <th>EN</th>
      <th>ZH</th>
      <th>EN</th>
      <th>ZH</th>
      <th>EN</th>
      <th>ZH</th>
      <th>EN</th>
      <th>ZH</th>
      <th>EN</th>
      <th>ZH</th>
      <th>EN</th>
      <th>ZH</th>
      <th>EN</th>
      <th>ZH</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="11">Pipeline Tools</td>
      <td>ours</td>
      <td>0.15</td>
      <td>0.249</td>
      <td>0.06</td>
      <td>0.107</td>
      <td>0.312</td>
      <td>0.590</td>
      <td>-</td>
      <td>-</td>
      <td>78.1</td>
      <td>78.4</td>
      <td>0.17</td>
      <td>0.15</td>
      <td>0.081</td>
      <td>0.14</td>
    </tr>
    <tr>
      <td>MinerU-0.9.3</td>
      <td>0.15</td>
      <td>0.357</td>
      <td>0.06</td>
      <td>0.215</td>
      <td>0.278</td>
      <td>0.577</td>
      <td>-</td>
      <td>-</td>
      <td>78.6</td>
      <td>62.1</td>
      <td>0.18</td>
      <td>0.344</td>
      <td>0.079</td>
      <td>0.292</td>
    </tr>
    <tr>
      <td>Marker-1.8.2</td>
      <td>0.295</td>
      <td>0.485</td>
      <td>0.08</td>
      <td>0.288</td>
      <td>0.373</td>
      <td>0.655</td>
      <td>-</td>
      <td>-</td>
      <td>69.1</td>
      <td>55.6</td>
      <td>0.619</td>
      <td>0.672</td>
      <td>0.117</td>
      <td>0.323</td>
    </tr>
    <tr>
      <td>Marker-1.2.3</td>
      <td>0.336</td>
      <td>0.556</td>
      <td>0.08</td>
      <td>0.315</td>
      <td>0.53</td>
      <td>0.883</td>
      <td>-</td>
      <td>-</td>
      <td>67.6</td>
      <td>49.2</td>
      <td>0.619</td>
      <td>0.685</td>
      <td>0.114</td>
      <td>0.34</td>
    </tr>
    <tr>
      <td>Docling-2.36.1</td>
      <td>0.625</td>
      <td>0.690</td>
      <td>0.524</td>
      <td>0.571</td>
      <td>0.999</td>
      <td>1</td>
      <td>-</td>
      <td>-</td>
      <td>58.6</td>
      <td>46.7</td>
      <td>0.638</td>
      <td>0.729</td>
      <td>0.343</td>
      <td>0.460</td>
    </tr>
    <tr>
      <td>Docling-2.14.0</td>
      <td>0.589</td>
      <td>0.909</td>
      <td>0.416</td>
      <td>0.987</td>
      <td>0.999</td>
      <td>1</td>
      <td>-</td>
      <td>-</td>
      <td>61.3</td>
      <td>25.0</td>
      <td>0.627</td>
      <td>0.810</td>
      <td>0.313</td>
      <td>0.837</td>
    </tr>
    <tr>
      <td>Pix2Text-1.1.4</td>
      <td>0.341</td>
      <td>0.586</td>
      <td>0.221</td>
      <td>0.517</td>
      <td>0.303</td>
      <td>0.586</td>
      <td>-</td>
      <td>-</td>
      <td>76.0</td>
      <td>66.4</td>
      <td>0.576</td>
      <td>0.645</td>
      <td>0.265</td>
      <td>0.596</td>
    </tr>
    <tr>
      <td>Pix2Text-1.1.2.3</td>
      <td>0.32</td>
      <td>0.528</td>
      <td>0.138</td>
      <td>0.356</td>
      <td>0.276</td>
      <td>0.611</td>
      <td>-</td>
      <td>-</td>
      <td>73.6</td>
      <td>66.2</td>
      <td>0.584</td>
      <td>0.645</td>
      <td>0.281</td>
      <td>0.499</td>
    </tr>
    <tr>
      <td>Unstructured</td>
      <td>0.599</td>
      <td>0.716</td>
      <td>0.198</td>
      <td>0.481</td>
      <td>0.999</td>
      <td>1</td>
      <td>-</td>
      <td>-</td>
      <td>0</td>
      <td>0.064</td>
      <td>1</td>
      <td>0.998</td>
      <td>0.145</td>
      <td>0.387</td>
    </tr>
    <tr>
      <td>OpenParse</td>
      <td>0.646</td>
      <td>0.814</td>
      <td>0.681</td>
      <td>0.974</td>
      <td>0.996</td>
      <td>1</td>
      <td>-</td>
      <td>-</td>
      <td>64.8</td>
      <td>27.5</td>
      <td>0.284</td>
      <td>0.639</td>
      <td>0.595</td>
      <td>0.641</td>
    </tr>
    
  </tbody>
</table>

## 使用
基于https://github.com/opendatalab/OmniDocBench框架来测评

1. 安装对应版本的工具，参考上面链接的安装

2. 下载对应数据集到data

3. 使用pdf2md下面的文件进行解析（需要修改路径）

4. 按照Omnidocbench的格式要求传入路径，得到结果（需要修改路径）

## 文件说明
file：解析后的结果<br>
log：解析日志<br>
pdf2md：解析脚本代码<br>
pics：指标截图


