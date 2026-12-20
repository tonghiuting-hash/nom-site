#!/bin/sh
# Downloads the site photos from the old Wix media host into docs/assets/
set -e
cd "$(dirname "$0")"
mkdir -p docs/assets
curl -fsSL -o "docs/assets/hero.jpg" "https://static.wixstatic.com/media/ca8525_8792fd463c48434cbe1620d7b97c4d92~mv2.jpeg" || echo "FAILED: hero.jpg"
curl -fsSL -o "docs/assets/bowl.jpg" "https://static.wixstatic.com/media/ca8525_16a6bebcfaeb494ea67d8f29734f65e5~mv2.jpeg" || echo "FAILED: bowl.jpg"
curl -fsSL -o "docs/assets/smoothie.jpg" "https://static.wixstatic.com/media/ca8525_847b622e68814857b1872f1563f82fcc~mv2.jpg" || echo "FAILED: smoothie.jpg"
curl -fsSL -o "docs/assets/bagel.jpg" "https://static.wixstatic.com/media/ca8525_dea4705f2ac149308c6cf8e5b6c32f49~mv2.jpeg" || echo "FAILED: bagel.jpg"
curl -fsSL -o "docs/assets/croissant.jpg" "https://static.wixstatic.com/media/ca8525_dfbe3863280f451b948b17012f930699~mv2.jpeg" || echo "FAILED: croissant.jpg"
curl -fsSL -o "docs/assets/sourdough.png" "https://static.wixstatic.com/media/ca8525_7d55ac2c6554469ea10aaf5cddea62db~mv2.png" || echo "FAILED: sourdough.png"
curl -fsSL -o "docs/assets/seasonal.jpg" "https://static.wixstatic.com/media/ca8525_021c3516cd124145832e1d8234d0c5dd~mv2.jpeg" || echo "FAILED: seasonal.jpg"
curl -fsSL -o "docs/assets/extra-1.jpg" "https://static.wixstatic.com/media/ca8525_ed4cc10d0f9a40949ba6f49fe88d83ac~mv2.jpeg" || echo "FAILED: extra-1.jpg"
curl -fsSL -o "docs/assets/extra-2.png" "https://static.wixstatic.com/media/ca8525_7114a1bc0d8443f6b1367fb3fa52be52~mv2.png" || echo "FAILED: extra-2.png"
curl -fsSL -o "docs/assets/extra-3.jpg" "https://static.wixstatic.com/media/ca8525_c0b02a9ac69748278832a20d342be243~mv2.jpeg" || echo "FAILED: extra-3.jpg"
curl -fsSL -o "docs/assets/extra-4.jpg" "https://static.wixstatic.com/media/ca8525_d9fa20ec6e2745178e1a6e2aef1ab222~mv2.jpeg" || echo "FAILED: extra-4.jpg"
curl -fsSL -o "docs/assets/extra-5.jpg" "https://static.wixstatic.com/media/ca8525_917cfd34cddf44149fe8a8c7dbbf894d~mv2.jpeg" || echo "FAILED: extra-5.jpg"
curl -fsSL -o "docs/assets/extra-6.png" "https://static.wixstatic.com/media/ca8525_50c4aaf0e6de456b9c626a124a6533ff~mv2.png" || echo "FAILED: extra-6.png"
curl -fsSL -o "docs/assets/extra-7.jpg" "https://static.wixstatic.com/media/ca8525_f87054f8b68b4973b7cc65f22cfd837b~mv2.jpg" || echo "FAILED: extra-7.jpg"
curl -fsSL -o "docs/assets/extra-8.png" "https://static.wixstatic.com/media/ca8525_1d0fe5e132054ee8a56daea7f2890270~mv2.png" || echo "FAILED: extra-8.png"
curl -fsSL -o "docs/assets/extra-9.png" "https://static.wixstatic.com/media/ca8525_78744cf275954e3bb0039b5199279235~mv2.png" || echo "FAILED: extra-9.png"
curl -fsSL -o "docs/assets/extra-10.png" "https://static.wixstatic.com/media/ca8525_575b50f44b8f47a08a38f99eea8d8b05~mv2.png" || echo "FAILED: extra-10.png"
curl -fsSL -o "docs/assets/extra-11.jpg" "https://static.wixstatic.com/media/ca8525_bf7fb81784bc408a95a6a0719556b96c~mv2.jpeg" || echo "FAILED: extra-11.jpg"
echo "done"
