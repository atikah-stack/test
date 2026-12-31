# V2.1 — tambahan pada plan.py (V1 dikekalkan: susunan, harga, dialog, tempoh, speed ramp)
import numpy as np
HOOK_Y = (360, 540); HOOK_H = (72, 88); HOOK_GAP = 20
ZOOM = ((23.20, 1.00), (24.15, 1.02), (25.40, 1.00))        # halaman 8, video sahaja
# (id, nama, ukuran, sumber0, sumber1, gaya) — tetingkap halaman 4, disahkan pada timeline akhir. A = label; C = label + pelan mini
ROOMS = [(1,'Veranda','15′ × 5′',32.6,35.4,'A'),(2,'Entrance','11′ × 5′',40.8,44.2,'A'),(3,'Ruang Tamu','16′ × 15′',49.1,52.2,'C'),
 (4,'Ruang Makan','12′ × 15′',56.0,59.1,'A'),(5,'Ruang Keluarga','18′ × 11′',61.1,64.0,'C'),(6,'Dapur','15′ × 14′',66.4,69.6,'A'),
 (7,'Ruang Dobi','5′ × 6′',72.2,74.8,'A'),(8,'Stor','10′ × 6′',77.1,80.0,'A'),(9,'Bilik Tidur Utama','20′ × 17′',90.1,93.2,'C'),
 (10,'Bilik Air 1','8′ × 6′',98.0,101.2,'A'),(11,'Bilik Tidur 2','12′ × 11′',108.9,111.8,'C'),(12,'Bilik Air 2','6′ × 5′',116.7,119.7,'A'),
 (13,'Bilik Tidur 3','12′ × 12′',128.3,131.0,'C'),(14,'Bilik Tidur 4','11′ × 14′',136.1,139.1,'C'),(15,'Bilik Air 3','8′ × 5′',145.0,147.9,'A')]
LAB_Y = (1345, 1424); PLAN_C = (212, 420)
# skema halaman 4 (tanpa skala)
PLAN = {1:(135,1031,380,1117),2:(382,890,567,994),3:(135,766,380,1029),4:(135,579,380,764),5:(383,526,637,764),6:(135,331,380,577),7:(135,235,222,330),
 8:(224,235,380,330),9:(568,766,840,1029),10:(745,766,840,887),11:(639,430,840,764),12:(710,677,840,764),13:(639,235,840,428),14:(383,235,566,524),15:(568,235,637,365)}
