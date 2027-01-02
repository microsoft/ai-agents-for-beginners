[![ಉತ್ತಮ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸುವುದು ಹೇಗೆ](../../../translated_images/kn/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(ಈ ಪಾಠದ ವೀಡಿಯೊವನ್ನು ವೀಕ್ಷಿಸಲು ಮೇಲಿನ ಚಿತ್ರವನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ)_

# ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿ

ಟೂಲ್‌ಗಳು ಆಸಕ್ತಿದಾಯಕವಾಗಿವೆ, ಏಕೆಂದರೆ ಅವು AI ಏಜೆಂಟ್‌ಗಳಿಗೆ ಇನ್ನಷ್ಟು ವ್ಯಾಪಕ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಒದಗಿಸುತ್ತವೆ. ಏಜೆಂಟ್‌ಗೆ ನಿರ್ವಹಿಸಲು ಸೀಮಿತ ಕಾರ್ಯಗಳಿರುವ ಬದಲು, ಟೂಲ್ ಅನ್ನು ಸೇರಿಸುವ ಮೂಲಕ ಅದು ಈಗ ಹಲವಾರು ಕಾರ್ಯಗಳನ್ನು ನಿರ್ವಹಿಸಬಹುದು. ಈ ಅಧ್ಯಾಯದಲ್ಲಿ, AI ಏಜೆಂಟ್‌ಗಳು ತಮ್ಮ ಗುರಿಗಳನ್ನು ಸಾಧಿಸಲು ನಿರ್ದಿಷ್ಟ ಟೂಲ್‌ಗಳನ್ನು ಹೇಗೆ ಬಳಸಬಹುದು ಎಂಬುದನ್ನು ವಿವರಿಸುವ ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತೇವೆ.

## ಪರಿಚಯ

ಈ ಪಾಠದಲ್ಲಿ, ನಾವು ಈ ಕೆಳಗಿನ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತೇವೆ:

- ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿ ಎಂದರೇನು?
- ಇದನ್ನು ಯಾವ ಬಳಕೆಯ ಸಂದರ್ಭಗಳಿಗೆ ಅನ್ವಯಿಸಬಹುದು?
- ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಜಾರಿಗೊಳಿಸಲು ಅಗತ್ಯವಿರುವ/ಅಂಶಗಳು ಯಾವುವು?
- ವಿಶ್ವಾಸಾರ್ಹ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಬಳಸುವಾಗ ಯಾವ ವಿಶೇಷ ಅಂಶಗಳನ್ನು ಪರಿಗಣಿಸಬೇಕು?

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು ಹೀಗೆ ಮಾಡಬಲ್ಲಿರಿ:

- ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿ ಮತ್ತು ಅದರ ಉದ್ದೇಶವನ್ನು ವಿವರಿಸುವುದು.
- ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿ ಅನ್ವಯವಾಗುವ ಬಳಕೆಯ ಸಂದರ್ಭಗಳನ್ನು ಗುರುತಿಸುವುದು.
- ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಜಾರಿಗೊಳಿಸಲು ಅಗತ್ಯವಿರುವ ಪ್ರಮುಖ ಅಂಶಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು.
- ಈ ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಬಳಸುವ AI ಏಜೆಂಟ್‌ಗಳ ವಿಶ್ವಾಸಾರ್ಹತೆಯನ್ನು ಖಚಿತಪಡಿಸಲು ಬೇಕಾದ ಅಂಶಗಳನ್ನು ಗುರುತಿಸುವುದು.

## ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿ ಎಂದರೇನು?

ಈ **ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿ** ನಿರ್ದಿಷ್ಟ ಗುರಿಗಳನ್ನು ಸಾಧಿಸಲು ಬಾಹ್ಯ ಟೂಲ್‌ಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸುವ ಸಾಮರ್ಥ್ಯವನ್ನು LLMಗಳಿಗೆ ಒದಗಿಸುವುದರ ಮೇಲೆ ಕೇಂದ್ರೀಕರಿಸುತ್ತದೆ. ಟೂಲ್‌ಗಳು ಎಂದರೆ ಕಾರ್ಯಗಳನ್ನು ನಿರ್ವಹಿಸಲು ಏಜೆಂಟ್ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಕೋಡ್. ಟೂಲ್ ಒಂದು ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ನಂತಹ ಸರಳ ಫಂಕ್ಷನ್ ಆಗಿರಬಹುದು ಅಥವಾ ಷೇರು ಬೆಲೆ ಹುಡುಕಾಟ ಅಥವಾ ಹವಾಮಾನ ಮುನ್ಸೂಚನೆಯಂತಹ ಮೂರನೇ ವ್ಯಕ್ತಿಯ ಸೇವೆಗೆ API ಕರೆ ಆಗಿರಬಹುದು. AI ಏಜೆಂಟ್‌ಗಳ ಸಂದರ್ಭದಲ್ಲಿ, ಪ್ರತಿಕ್ರಿಯೆಯಾಗಿ ಏಜೆಂಟ್‌ಗಳು ಕಾರ್ಯಗತಗೊಳಿಸುವಂತೆ ಟೂಲ್‌ಗಳನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸಲಾಗುತ್ತದೆ **ಮಾದರಿಯಿಂದ ರಚಿಸಲಾದ ಫಂಕ್ಷನ್ ಕರೆಗಳಿಗೆ**.

## ಇದನ್ನು ಯಾವ ಬಳಕೆಯ ಸಂದರ್ಭಗಳಿಗೆ ಅನ್ವಯಿಸಬಹುದು?

AI ಏಜೆಂಟ್‌ಗಳು ಸಂಕೀರ್ಣ ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು, ಮಾಹಿತಿಯನ್ನು ಹಿಂಪಡೆಯಲು ಅಥವಾ ನಿರ್ಧಾರಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳಲು ಟೂಲ್‌ಗಳನ್ನು ಬಳಸಬಹುದು. ಡೇಟಾಬೇಸ್‌ಗಳು, ವೆಬ್ ಸೇವೆಗಳು ಅಥವಾ ಕೋಡ್ ಇಂಟರ್‌ಪ್ರಿಟರ್‌ಗಳಂತಹ ಬಾಹ್ಯ ವ್ಯವಸ್ಥೆಗಳೊಂದಿಗೆ ಡೈನಾಮಿಕ್ ಸಂವಹನ ಅಗತ್ಯವಿರುವ ಸಂದರ್ಭಗಳಲ್ಲಿ ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಸಾಮಾನ್ಯವಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ. ಈ ಸಾಮರ್ಥ್ಯವು ಈ ಕೆಳಗಿನಂತಹ ಹಲವು ವಿಭಿನ್ನ ಬಳಕೆಯ ಸಂದರ್ಭಗಳಿಗೆ ಉಪಯುಕ್ತವಾಗಿದೆ:

- **ಡೈನಾಮಿಕ್ ಮಾಹಿತಿ ಹಿಂಪಡೆಯುವಿಕೆ:** ನವೀಕೃತ ಡೇಟಾವನ್ನು ಪಡೆಯಲು ಏಜೆಂಟ್‌ಗಳು ಬಾಹ್ಯ APIಗಳು ಅಥವಾ ಡೇಟಾಬೇಸ್‌ಗಳನ್ನು ಪ್ರಶ್ನಿಸಬಹುದು (ಉದಾ., ಡೇಟಾ ವಿಶ್ಲೇಷಣೆಗಾಗಿ SQLite ಡೇಟಾಬೇಸ್ ಅನ್ನು ಪ್ರಶ್ನಿಸುವುದು, ಷೇರು ಬೆಲೆಗಳು ಅಥವಾ ಹವಾಮಾನ ಮಾಹಿತಿಯನ್ನು ಪಡೆಯುವುದು).
- **ಕೋಡ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಮತ್ತು ವ್ಯಾಖ್ಯಾನ:** ಗಣಿತದ ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಹರಿಸಲು, ವರದಿಗಳನ್ನು ರಚಿಸಲು ಅಥವಾ ಸಿಮ್ಯುಲೇಷನ್‌ಗಳನ್ನು ನಡೆಸಲು ಏಜೆಂಟ್‌ಗಳು ಕೋಡ್ ಅಥವಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದು.
- **ವರ್ಕ್‌ಫ್ಲೋ ಸ್ವಯಂಚಾಲನೆ:** ಕಾರ್ಯ ವೇಳಾಪಟ್ಟಿಗಳು, ಇಮೇಲ್ ಸೇವೆಗಳು ಅಥವಾ ಡೇಟಾ ಪೈಪ್‌ಲೈನ್‌ಗಳಂತಹ ಟೂಲ್‌ಗಳನ್ನು ಸಂಯೋಜಿಸುವ ಮೂಲಕ ಪುನರಾವರ್ತಿತ ಅಥವಾ ಹಲವು ಹಂತಗಳ ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸುವುದು.
- **ಗ್ರಾಹಕ ಬೆಂಬಲ:** ಬಳಕೆದಾರರ ಪ್ರಶ್ನೆಗಳನ್ನು ಪರಿಹರಿಸಲು ಏಜೆಂಟ್‌ಗಳು CRM ವ್ಯವಸ್ಥೆಗಳು, ಟಿಕೆಟ್ ನಿರ್ವಹಣಾ ವೇದಿಕೆಗಳು ಅಥವಾ ಜ್ಞಾನ ಭಂಡಾರಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಬಹುದು.
- **ವಿಷಯ ರಚನೆ ಮತ್ತು ಸಂಪಾದನೆ:** ವಿಷಯ ರಚನೆ ಕಾರ್ಯಗಳಿಗೆ ನೆರವಾಗಲು ಏಜೆಂಟ್‌ಗಳು ವ್ಯಾಕರಣ ಪರೀಕ್ಷಕಗಳು, ಪಠ್ಯ ಸಾರಾಂಶಕಾರರು ಅಥವಾ ವಿಷಯ ಸುರಕ್ಷತಾ ಮೌಲ್ಯಮಾಪಕಗಳಂತಹ ಟೂಲ್‌ಗಳನ್ನು ಬಳಸಬಹುದು.

## ಯಾವ ಅಂಶಗಳು/ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಜಾರಿಗೊಳಿಸಲು ಅಗತ್ಯವಿರುವ ಮೂಲ ಘಟಕಗಳಾಗಿವೆ?

ಈ ಮೂಲ ಘಟಕಗಳು AI ಏಜೆಂಟ್‌ಗೆ ವ್ಯಾಪಕ ಶ್ರೇಣಿಯ ಕಾರ್ಯಗಳನ್ನು ನಿರ್ವಹಿಸಲು ನೆರವಾಗುತ್ತವೆ. ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಜಾರಿಗೊಳಿಸಲು ಬೇಕಾದ ಪ್ರಮುಖ ಅಂಶಗಳನ್ನು ಪರಿಶೀಲಿಸೋಣ:

- **ಫಂಕ್ಷನ್/ಟೂಲ್ ಸ್ಕೀಮಾಗಳು**: ಫಂಕ್ಷನ್ ಹೆಸರು, ಉದ್ದೇಶ, ಅಗತ್ಯ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು ಮತ್ತು ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್‌ಗಳು ಸೇರಿದಂತೆ ಲಭ್ಯವಿರುವ ಟೂಲ್‌ಗಳ ವಿವರವಾದ ವ್ಯಾಖ್ಯಾನಗಳು. ಈ ಸ್ಕೀಮಾಗಳು ಯಾವ ಟೂಲ್‌ಗಳು ಲಭ್ಯವಿವೆ ಮತ್ತು ಮಾನ್ಯ ವಿನಂತಿಗಳನ್ನು ಹೇಗೆ ರಚಿಸಬೇಕು ಎಂಬುದನ್ನು LLM ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ನೆರವಾಗುತ್ತವೆ.

- **ಫಂಕ್ಷನ್ ಕಾರ್ಯಗತಗೊಳಿಸುವ ತರ್ಕ**: ಬಳಕೆದಾರರ ಉದ್ದೇಶ ಮತ್ತು ಸಂಭಾಷಣೆಯ ಸಂದರ್ಭದ ಆಧಾರದ ಮೇಲೆ ಟೂಲ್‌ಗಳನ್ನು ಹೇಗೆ ಮತ್ತು ಯಾವಾಗ ಕರೆಯಬೇಕು ಎಂಬುದನ್ನು ಇದು ನಿಯಂತ್ರಿಸುತ್ತದೆ. ಇದರಲ್ಲಿ ಯೋಜಕ ಮಾಡ್ಯೂಲ್‌ಗಳು, ಮಾರ್ಗನಿರ್ದೇಶನ ವ್ಯವಸ್ಥೆಗಳು ಅಥವಾ ಟೂಲ್ ಬಳಕೆಯನ್ನು ಡೈನಾಮಿಕ್ ಆಗಿ ನಿರ್ಧರಿಸುವ ಷರತ್ತುಬದ್ಧ ಹರಿವುಗಳು ಇರಬಹುದು.

- **ಸಂದೇಶ ನಿರ್ವಹಣಾ ವ್ಯವಸ್ಥೆ**: ಬಳಕೆದಾರರ ಇನ್‌ಪುಟ್‌ಗಳು, LLM ಪ್ರತಿಕ್ರಿಯೆಗಳು, ಟೂಲ್ ಕರೆಗಳು ಮತ್ತು ಟೂಲ್ ಔಟ್‌ಪುಟ್‌ಗಳ ನಡುವಿನ ಸಂಭಾಷಣೆಯ ಹರಿವನ್ನು ನಿರ್ವಹಿಸುವ ಘಟಕಗಳು.

- **ಟೂಲ್ ಏಕೀಕರಣ ಚೌಕಟ್ಟು**: ಸರಳ ಫಂಕ್ಷನ್‌ಗಳಾಗಿರಲಿ ಅಥವಾ ಸಂಕೀರ್ಣ ಬಾಹ್ಯ ಸೇವೆಗಳಾಗಿರಲಿ, ಏಜೆಂಟ್ ಅನ್ನು ವಿವಿಧ ಟೂಲ್‌ಗಳಿಗೆ ಸಂಪರ್ಕಿಸುವ ಮೂಲಸೌಕರ್ಯ.

- **ದೋಷ ನಿರ್ವಹಣೆ ಮತ್ತು ಮೌಲ್ಯೀಕರಣ**: ಟೂಲ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯಲ್ಲಿನ ವೈಫಲ್ಯಗಳನ್ನು ನಿಭಾಯಿಸಲು, ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಮೌಲ್ಯೀಕರಿಸಲು ಮತ್ತು ಅನಿರೀಕ್ಷಿತ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ನಿರ್ವಹಿಸಲು ಬಳಸುವ ವಿಧಾನಗಳು.

- **ಸ್ಥಿತಿ ನಿರ್ವಹಣೆ**: ಹಲವು ಹಂತಗಳ ಸಂವಹನಗಳಲ್ಲಿ ಸ್ಥಿರತೆಯನ್ನು ಖಚಿತಪಡಿಸಲು ಸಂಭಾಷಣೆಯ ಸಂದರ್ಭ, ಹಿಂದಿನ ಟೂಲ್ ಸಂವಹನಗಳು ಮತ್ತು ಶಾಶ್ವತ ಡೇಟಾವನ್ನು ದಾಖಲಿಸುತ್ತದೆ.

ಮುಂದೆ, ಫಂಕ್ಷನ್/ಟೂಲ್ ಕರೆಯುವಿಕೆಯನ್ನು ವಿವರವಾಗಿ ನೋಡೋಣ.
 
### ಫಂಕ್ಷನ್/ಟೂಲ್ ಕರೆ

ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿಗಳಿಗೆ ಸಾಮರ್ಥ್ಯ ಒದಗಿಸುವ ಪ್ರಮುಖ ವಿಧಾನವೆಂದರೆ ಫಂಕ್ಷನ್ ಕರೆ (LLMಗಳು) ಟೂಲ್‌ಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಲು. ‘ಫಂಕ್ಷನ್’ ಮತ್ತು ‘ಟೂಲ್’ ಪದಗಳನ್ನು ಪರಸ್ಪರ ಬದಲಿಯಾಗಿ ಬಳಸುವುದನ್ನು ನೀವು ಆಗಾಗ್ಗೆ ಕಾಣಬಹುದು, ಏಕೆಂದರೆ ‘ಫಂಕ್ಷನ್‌ಗಳು’ (ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ ಕೋಡ್‌ನ ಬ್ಲಾಕ್‌ಗಳು) ಏಜೆಂಟ್‌ಗಳು ಕಾರ್ಯಗಳನ್ನು ನಿರ್ವಹಿಸಲು ಬಳಸುವ ‘ಟೂಲ್‌ಗಳು’. ಫಂಕ್ಷನ್‌ನ ಕೋಡ್ ಅನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲು, ಬಳಕೆದಾರರ ವಿನಂತಿಯನ್ನು LLM ಫಂಕ್ಷನ್‌ನ ವಿವರಣೆಯೊಂದಿಗೆ ಹೋಲಿಸಬೇಕು. ಇದಕ್ಕಾಗಿ ಲಭ್ಯವಿರುವ ಎಲ್ಲಾ ಫಂಕ್ಷನ್‌ಗಳ ವಿವರಣೆಗಳನ್ನು ಒಳಗೊಂಡ ಸ್ಕೀಮಾವನ್ನು LLMಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ. ನಂತರ LLM ಕಾರ್ಯಕ್ಕೆ ಅತ್ಯಂತ ಸೂಕ್ತವಾದ ಫಂಕ್ಷನ್ ಅನ್ನು ಆಯ್ಕೆಮಾಡಿ ಅದರ ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತದೆ. ಆಯ್ಕೆಮಾಡಿದ ಫಂಕ್ಷನ್ ಅನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗುತ್ತದೆ; ಅದರ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು LLMಗೆ ಹಿಂದಿರುಗಿಸಲಾಗುತ್ತದೆ ಮತ್ತು LLM ಆ ಮಾಹಿತಿಯನ್ನು ಬಳಸಿ ಬಳಕೆದಾರರ ವಿನಂತಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ.

ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ಜಾರಿಗೊಳಿಸಲು ಡೆವಲಪರ್‌ಗಳಿಗೆ ಇವು ಬೇಕಾಗುತ್ತವೆ:

1. ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ಬೆಂಬಲಿಸುವ LLM ಮಾದರಿ
2. ಫಂಕ್ಷನ್ ವಿವರಣೆಗಳನ್ನು ಒಳಗೊಂಡ ಸ್ಕೀಮಾ
3. ವಿವರಿಸಿದ ಪ್ರತಿಯೊಂದು ಫಂಕ್ಷನ್‌ಗೂ ಕೋಡ್

ಇದನ್ನು ವಿವರಿಸಲು ನಗರವೊಂದರ ಪ್ರಸ್ತುತ ಸಮಯವನ್ನು ಪಡೆಯುವ ಉದಾಹರಣೆಯನ್ನು ಬಳಸೋಣ:

1. **ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ಬೆಂಬಲಿಸುವ LLM ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:**

    ಎಲ್ಲಾ ಮಾದರಿಗಳೂ ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ನೀವು ಬಳಸುತ್ತಿರುವ LLM ಅದನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುವುದು ಮುಖ್ಯ.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ. Azure OpenAI ವಿರುದ್ಧ OpenAI ಕ್ಲೈಂಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುವ ಮೂಲಕ ನಾವು ಆರಂಭಿಸಬಹುದು **Responses API** (ಸ್ಥಿರ `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್ — ಇದರ ಅಗತ್ಯವಿಲ್ಲ `api_version` ಯಾವುದೂ). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **ಫಂಕ್ಷನ್ ಸ್ಕೀಮಾವನ್ನು ರಚಿಸಿ**:

    ಮುಂದೆ, ಫಂಕ್ಷನ್ ಹೆಸರು, ಫಂಕ್ಷನ್ ಏನು ಮಾಡುತ್ತದೆ ಎಂಬ ವಿವರಣೆ ಮತ್ತು ಫಂಕ್ಷನ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳ ಹೆಸರುಗಳು ಹಾಗೂ ವಿವರಣೆಗಳನ್ನು ಒಳಗೊಂಡ JSON ಸ್ಕೀಮಾವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತೇವೆ.
    ನಂತರ ಈ ಸ್ಕೀಮಾವನ್ನು ಹಿಂದೆ ರಚಿಸಿದ ಕ್ಲೈಂಟ್‌ಗೆ, ಸ್ಯಾನ್ ಫ್ರಾನ್ಸಿಸ್ಕೋದಲ್ಲಿನ ಸಮಯವನ್ನು ಹುಡುಕುವ ಬಳಕೆದಾರರ ವಿನಂತಿಯೊಂದಿಗೆ ಕಳುಹಿಸುತ್ತೇವೆ. ಇಲ್ಲಿ ಗಮನಿಸಬೇಕಾದ ಮುಖ್ಯ ವಿಷಯವೆಂದರೆ, ಹಿಂತಿರುಗಿಸುವುದು **ಟೂಲ್ ಕರೆ** ಆಗಿರುತ್ತದೆ, **ಅಲ್ಲ** ಪ್ರಶ್ನೆಗೆ ಅಂತಿಮ ಉತ್ತರ. ಮೊದಲೇ ಹೇಳಿದಂತೆ, ಕಾರ್ಯಕ್ಕೆ ತಾನು ಆಯ್ಕೆಮಾಡಿದ ಫಂಕ್ಷನ್‌ನ ಹೆಸರನ್ನೂ ಅದಕ್ಕೆ ಕಳುಹಿಸಬೇಕಾದ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನೂ LLM ಹಿಂದಿರುಗಿಸುತ್ತದೆ.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **ಕಾರ್ಯವನ್ನು ನಿರ್ವಹಿಸಲು ಅಗತ್ಯವಿರುವ ಫಂಕ್ಷನ್ ಕೋಡ್:**

    ಈಗ ಯಾವ ಫಂಕ್ಷನ್ ಅನ್ನು ಚಲಾಯಿಸಬೇಕು ಎಂದು LLM ಆಯ್ಕೆಮಾಡಿರುವುದರಿಂದ, ಕಾರ್ಯವನ್ನು ನಿರ್ವಹಿಸುವ ಕೋಡ್ ಅನ್ನು ಜಾರಿಗೊಳಿಸಿ ಕಾರ್ಯಗತಗೊಳಿಸಬೇಕು.
    Python ಬಳಸಿ ಪ್ರಸ್ತುತ ಸಮಯವನ್ನು ಪಡೆಯುವ ಕೋಡ್ ಅನ್ನು ನಾವು ಜಾರಿಗೊಳಿಸಬಹುದು. ಅಂತಿಮ ಫಲಿತಾಂಶವನ್ನು ಪಡೆಯಲು response_message ನಿಂದ ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಹೊರತೆಗೆಯುವ ಕೋಡ್ ಕೂಡ ಬರೆಯಬೇಕಾಗುತ್ತದೆ response_message ಅಂತಿಮ ಫಲಿತಾಂಶವನ್ನು ಪಡೆಯಲು.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

ಫಂಕ್ಷನ್ ಕರೆ ಬಹುತೇಕ ಎಲ್ಲ ಏಜೆಂಟ್ ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸಗಳ ಕೇಂದ್ರಭಾಗವಾಗಿದೆ. ಆದರೆ ಅದನ್ನು ಮೊದಲಿನಿಂದಲೇ ಜಾರಿಗೊಳಿಸುವುದು ಕೆಲವೊಮ್ಮೆ ಸವಾಲಿನದ್ದಾಗಿರಬಹುದು.
ನಾವು [ಪಾಠ 2](../../../02-explore-agentic-frameworks) ರಲ್ಲಿ ಕಲಿತಂತೆ, ಏಜೆಂಟ್ ಚೌಕಟ್ಟುಗಳು ಟೂಲ್ ಬಳಕೆಯನ್ನು ಜಾರಿಗೊಳಿಸಲು ಪೂರ್ವನಿರ್ಮಿತ ಮೂಲ ಘಟಕಗಳನ್ನು ಒದಗಿಸುತ್ತವೆ.
 
## ಏಜೆಂಟ್ ಚೌಕಟ್ಟುಗಳೊಂದಿಗೆ ಟೂಲ್ ಬಳಕೆಯ ಉದಾಹರಣೆಗಳು

ವಿಭಿನ್ನ ಏಜೆಂಟ್ ಚೌಕಟ್ಟುಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಹೇಗೆ ಜಾರಿಗೊಳಿಸಬಹುದು ಎಂಬುದಕ್ಕೆ ಕೆಲವು ಉದಾಹರಣೆಗಳು ಇಲ್ಲಿವೆ:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಬಳಸುವ ಮುಕ್ತ ಮೂಲದ AI ಚೌಕಟ್ಟಾಗಿದೆ. Python ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಟೂಲ್‌ಗಳಾಗಿ ವ್ಯಾಖ್ಯಾನಿಸಲು ಅವಕಾಶ ನೀಡುವ ಮೂಲಕ ಇದು ಫಂಕ್ಷನ್ ಕರೆ ಬಳಸುವ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಸರಳಗೊಳಿಸುತ್ತದೆ `@tool` ಡೆಕೋರೇಟರ್ ಮೂಲಕ. ಮಾದರಿ ಮತ್ತು ನಿಮ್ಮ ಕೋಡ್ ನಡುವಿನ ಹಿಂದಕ್ಕೆ-ಮುಂದಕ್ಕೆ ಸಂವಹನವನ್ನು ಚೌಕಟ್ಟು ನಿರ್ವಹಿಸುತ್ತದೆ. ಜೊತೆಗೆ, ಇದರ ಮೂಲಕ File Search ಮತ್ತು Code Interpreter ನಂತಹ ಪೂರ್ವನಿರ್ಮಿತ ಟೂಲ್‌ಗಳನ್ನು ಬಳಸಬಹುದು `FoundryChatClient`.

Microsoft Agent Framework ಮೂಲಕ ಫಂಕ್ಷನ್ ಕರೆ ಮಾಡುವ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಕೆಳಗಿನ ಚಿತ್ರ ವಿವರಿಸುತ್ತದೆ:

![ಫಂಕ್ಷನ್ ಕರೆ](../../../translated_images/kn/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework ನಲ್ಲಿ, ಟೂಲ್‌ಗಳನ್ನು ಡೆಕೋರೇಟರ್‌ಗಳಿಂದ ಅಲಂಕರಿಸಿದ ಫಂಕ್ಷನ್‌ಗಳಾಗಿ ವ್ಯಾಖ್ಯಾನಿಸಲಾಗುತ್ತದೆ. ಹಿಂದೆ ನೋಡಿದ `get_current_time` ಫಂಕ್ಷನ್ ಅನ್ನು ಟೂಲ್ ಆಗಿ ಪರಿವರ್ತಿಸಲು ನಾವು `@tool` ಡೆಕೋರೇಟರ್ ಅನ್ನು ಬಳಸಬಹುದು. ಚೌಕಟ್ಟು ಫಂಕ್ಷನ್ ಮತ್ತು ಅದರ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸೀರಿಯಲೈಸ್ ಮಾಡಿ, LLMಗೆ ಕಳುಹಿಸಲು ಸ್ಕೀಮಾವನ್ನು ರಚಿಸುತ್ತದೆ.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### MCP ಸರ್ವರ್‌ನ ಟೂಲ್‌ಗಳು

ಟೂಲ್‌ಗಳು ನಿಮ್ಮದೇ ಕೋಡ್‌ನಲ್ಲಿರುವ ಫಂಕ್ಷನ್‌ಗಳಾಗಿರಬೇಕೆಂದಿಲ್ಲ. Model Context Protocol ಅನ್ನು ಬಳಸುವ ಸರ್ವರ್ (MCP, ಇದನ್ನು [ಪಾಠ 11](../11-agentic-protocols/README.md)) ರಲ್ಲಿ ಚರ್ಚಿಸಲಾಗಿದೆ; ಅದು ತನ್ನ ಸ್ಕೀಮಾಗಳೊಂದಿಗೆ ಟೂಲ್‌ಗಳನ್ನು ಪ್ರಕಟಿಸುತ್ತದೆ. ಡೆಕೋರೇಟರ್‌ನಿಂದ ಅಲಂಕರಿಸಿದ ಫಂಕ್ಷನ್ ಅನ್ನು ಸೀರಿಯಲೈಸ್ ಮಾಡುವ ರೀತಿಯಲ್ಲೇ ಚೌಟ್ಟು ಅವುಗಳನ್ನು ಲೋಡ್ ಮಾಡಬಹುದು. `MCPStreamableHTTPTool` ಅಂತಹ ಸರ್ವರ್‌ಗೆ HTTP ಮೂಲಕ ಸಂಪರ್ಕಿಸಿ, ಟೂಲ್ ಸ್ಕೀಮಾಗಳನ್ನು ಓದಿ, ಸ್ಥಳೀಯ ಟೂಲ್‌ಗಳ ಜೊತೆಗೆ ಅವುಗಳನ್ನು ಮಾದರಿಗೆ ಒದಗಿಸುತ್ತದೆ.

ಕೆಳಗಿನ ಉದಾಹರಣೆಯಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ವೆಬ್ ಹುಡುಕಾಟ ಸರ್ವರ್ ಅನ್ನು ಬಳಸಲಾಗಿದೆ <a href="https://keenable.ai" target="_blank">Keenable</a>. ಖಾತೆ ಅಥವಾ API ಕೀ ಇಲ್ಲದೆಯೇ ಇದನ್ನು ಉಚಿತವಾಗಿ ಬಳಸಬಹುದು (ಪ್ರತಿ IP ವಿಳಾಸಕ್ಕೆ ವಿನಂತಿಗಳ ಸಂಖ್ಯೆಗೆ ಮಿತಿ ಇದೆ), ಆದ್ದರಿಂದ ನಿಮಗೆ ಬೇಕಾಗುವ ಏಕೈಕ ರುಜುವಾತುಗಳು ನಿಮ್ಮ ಮಾದರಿಗೆ ಸಂಬಂಧಿಸಿದವು. ಯಾವುದೇ ದೂರಸ್ಥ ಟೂಲ್‌ನಂತೆಯೇ, ಮಾದರಿ ರಚಿಸುವ ಪ್ರಶ್ನೆಗಳನ್ನು ಆ ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

ಸರ್ವರ್ ಎರಡು ಟೂಲ್‌ಗಳನ್ನು ಪ್ರಕಟಿಸುತ್ತದೆ, `search_web_pages` ಮತ್ತು `fetch_page_content`. ಪ್ರಶ್ನೆಗೆ ಪ್ರಸ್ತುತ ಮಾಹಿತಿ ಬೇಕಾದಾಗ, ಮಾದರಿ `search_web_pages`ಅನ್ನು ಕರೆದು ಶೀರ್ಷಿಕೆಗಳು, URLಗಳು ಮತ್ತು ಪಠ್ಯದ ತುಣುಕುಗಳನ್ನು ಪಡೆಯುತ್ತದೆ; ನಂತರ ಅದರಿಂದ ಉತ್ತರವನ್ನು ರಚಿಸುತ್ತದೆ. ಇದು ಮೇಲಿನ `get_current_time` ಉದಾಹರಣೆಯಲ್ಲಿರುವ ಅದೇ ಪ್ರಕ್ರಿಯೆಯಾಗಿದೆ.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ಎರಡನೇ ಏಜೆಂಟ್ ಚೌಕಟ್ಟಲ್ಲ, ಬದಲಿಗೆ ನಿರ್ವಹಿತ ಸೇವೆಯಾಗಿದೆ. ಟೂಲ್ ಎಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದು ಮುಖ್ಯ: Foundry, Code Interpreter ನಂತಹ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಟೂಲ್‌ಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತದೆ; ಆದರೆ ಕಸ್ಟಮ್ ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಕಾರ್ಯಗತಗೊಳಿಸಿ ಅದರ ಫಲಿತಾಂಶವನ್ನು ಹಿಂದಿರುಗಿಸಬೇಕು. ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸವನ್ನು ಹಲವು ಹಂತಗಳಲ್ಲಿ ಉಳಿಸಬಹುದು; ಕ್ಲಾಸಿಕ್ thread/run API ಅಗತ್ಯವಿಲ್ಲ.

Contoso ಸಂಸ್ಥೆಯಲ್ಲಿನ ಮಾರಾಟ ವಿಶ್ಲೇಷಕರನ್ನು ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. ಸ್ಥಳೀಯ ಫಂಕ್ಷನ್ ಅಧಿಕೃತ ಮಾರಾಟ ಅಂಕಿಅಂಶಗಳನ್ನು ಹಿಂಪಡೆಯಬಹುದು. ನಂತರ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಟೂಲ್, ವಿಶ್ಲೇಷಕರ ವರ್ಕ್‌ಸ್ಟೇಷನ್‌ನಲ್ಲಿ ಮಾದರಿ ರಚಿಸಿದ ಕೋಡ್ ಅನ್ನು ಚಲಾಯಿಸದೆಯೇ ಆ ಅಂಕಿಅಂಶಗಳನ್ನು ವಿಶ್ಲೇಷಿಸಬಹುದು.

![ಕಾರ್ಯರೂಪದಲ್ಲಿರುವ ಏಜೆಂಟ್ ಸೇವೆ](../../../translated_images/kn/agent-service-in-action.34fb465c9a84659e.webp)

ಕೆಳಗಿನ ಉದಾಹರಣೆಯು ಕೃತಕ ಅಂಕಿಅಂಶಗಳನ್ನು ಬಳಸಿ ವಿಶ್ಲೇಷಣೆಯ ಹಂತವನ್ನು ಪ್ರತ್ಯೇಕಿಸುತ್ತದೆ. ಶಾಶ್ವತ ಏಜೆಂಟ್ ರಚಿಸದೆ, ಇದು ಪ್ರಾಜೆಕ್ಟ್‌ನ Responses API ಅನ್ನು ನೇರವಾಗಿ ಕರೆಯುತ್ತದೆ. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) ಬೆಂಬಲಿತ ಮಾದರಿ ಮತ್ತು ಪ್ರದೇಶದ ಅಗತ್ಯವಿರುತ್ತದೆ; ಇದಕ್ಕೆ ಪ್ರತ್ಯೇಕ ಕಂಟೇನರ್ ಶುಲ್ಕವೂ ವಿಧಿಸಬಹುದು. ಇದು **ಅಗತ್ಯವಿಲ್ಲ** ಈ ಪಾಠದ ನೋಟ್‌ಬುಕ್‌ಗೆ.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## ವಿಶ್ವಾಸಾರ್ಹ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿಯನ್ನು ಬಳಸುವಾಗ ಯಾವ ವಿಶೇಷ ಅಂಶಗಳನ್ನು ಪರಿಗಣಿಸಬೇಕು?

LLMಗಳು ಡೈನಾಮಿಕ್ ಆಗಿ ರಚಿಸುವ SQL ಕುರಿತು ಸಾಮಾನ್ಯವಾಗಿ ಇರುವ ಕಳವಳವೆಂದರೆ ಭದ್ರತೆ; ವಿಶೇಷವಾಗಿ SQL ಇಂಜೆಕ್ಷನ್ ಅಥವಾ ಡೇಟಾಬೇಸ್ ಅನ್ನು ಅಳಿಸುವುದು ಅಥವಾ ತಿರುಚುವಂತಹ ದುರುದ್ದೇಶದ ಕಾರ್ಯಗಳ ಅಪಾಯ. ಈ ಕಳವಳಗಳು ಸಮಂಜಸವಾದರೂ, ಡೇಟಾಬೇಸ್ ಪ್ರವೇಶ ಅನುಮತಿಗಳನ್ನು ಸರಿಯಾಗಿ ಕಾನ್ಫಿಗರ್ ಮಾಡುವ ಮೂಲಕ ಅವನ್ನು ಪರಿಣಾಮಕಾರಿಯಾಗಿ ತಗ್ಗಿಸಬಹುದು. ಹೆಚ್ಚಿನ ಡೇಟಾಬೇಸ್‌ಗಳಿಗೆ, ಡೇಟಾಬೇಸ್ ಅನ್ನು ಓದಲು-ಮಾತ್ರವಾಗಿಸುವುದು ಇದರಲ್ಲಿ ಸೇರಿದೆ. PostgreSQL ಅಥವಾ Azure SQL ನಂತಹ ಡೇಟಾಬೇಸ್ ಸೇವೆಗಳಿಗೆ, ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಓದಲು-ಮಾತ್ರದ (SELECT) ಪಾತ್ರವನ್ನು ನೀಡಬೇಕು.

ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಸುರಕ್ಷಿತ ಪರಿಸರದಲ್ಲಿ ಚಲಾಯಿಸುವುದರಿಂದ ರಕ್ಷಣೆ ಮತ್ತಷ್ಟು ಹೆಚ್ಚುತ್ತದೆ. ಎಂಟರ್‌ಪ್ರೈಸ್ ಸಂದರ್ಭಗಳಲ್ಲಿ, ಕಾರ್ಯಾಚರಣಾ ವ್ಯವಸ್ಥೆಗಳಿಂದ ಡೇಟಾವನ್ನು ಸಾಮಾನ್ಯವಾಗಿ ಹೊರತೆಗೆದು, ಬಳಕೆದಾರ ಸ್ನೇಹಿ ಸ್ಕೀಮಾ ಹೊಂದಿರುವ ಓದಲು-ಮಾತ್ರದ ಡೇಟಾಬೇಸ್ ಅಥವಾ ಡೇಟಾ ವೇರ್‌ಹೌಸ್‌ಗೆ ಪರಿವರ್ತಿಸಲಾಗುತ್ತದೆ. ಈ ವಿಧಾನವು ಡೇಟಾ ಸುರಕ್ಷಿತವಾಗಿರುವುದನ್ನು, ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು ಪ್ರವೇಶಕ್ಕೆ ಅನುಕೂಲವಾಗುವಂತೆ ಹೊಂದುವಿಕೆಯನ್ನು ಖಚಿತಪಡಿಸುತ್ತದೆ; ಜೊತೆಗೆ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ನಿರ್ಬಂಧಿತ, ಓದಲು-ಮಾತ್ರದ ಪ್ರವೇಶವನ್ನಷ್ಟೇ ನೀಡುತ್ತದೆ.

## ಮಾದರಿ ಕೋಡ್‌ಗಳು

ಪೂರ್ಣಗೊಳಿಸಿ [Foundry ನೋಟ್‌ಬುಕ್ ಸೆಟಪ್](../00-course-setup/README.md#verify-your-setup). Python ನೋಟ್‌ಬುಕ್ ಸ್ಥಳೀಯ ಟೂಲ್ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ; ಇದಕ್ಕೆ ದೂರಸ್ಥ ಟೂಲ್ ಸರ್ವರ್ ಅಥವಾ ಮಾದರಿ API ಕೀ ಅಗತ್ಯವಿಲ್ಲ.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## ಟೂಲ್ ಬಳಕೆ ವಿನ್ಯಾಸ ಮಾದರಿಗಳ ಕುರಿತು ಇನ್ನಷ್ಟು ಪ್ರಶ್ನೆಗಳಿವೆಯೇ?

ಸೇರಿಕೊಳ್ಳಿ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿಯಾಗಲು, ಕಚೇರಿ ಸಮಯದ ಅಧಿವೇಶನಗಳಲ್ಲಿ ಭಾಗವಹಿಸಲು ಮತ್ತು ನಿಮ್ಮ AI ಏಜೆಂಟ್‌ಗಳ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರ ಪಡೆಯಲು.

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service ಕಾರ್ಯಾಗಾರ</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer ಬಹು-ಏಜೆಂಟ್ ಕಾರ್ಯಾಗಾರ</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework ಪರಿಚಯ</a>

## ಈ ಏಜೆಂಟ್‌ನ ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆ (ಐಚ್ಛಿಕ)

ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿಯೋಜಿಸುವುದನ್ನು ಕಲಿತ ನಂತರ [ಪಾಠ 16](../16-deploying-scalable-agents/README.md), ಈ ಪಾಠದ ಏಜೆಂಟ್‌ನ ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆ ಮಾಡಬಹುದು: ಇದು ಇನ್ನೂ ತನ್ನ ಟೂಲ್‌ಗಳನ್ನು ಕರೆದು ಉತ್ತರಿಸುತ್ತದೆಯೇ? `TravelToolAgent` (ಇದು ಇನ್ನೂ ತನ್ನ ಟೂಲ್‌ಗಳನ್ನು ಕರೆದು ಉತ್ತರಿಸುತ್ತದೆಯೇ?) ಇದರೊಂದಿಗೆ [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)ನೋಡಿ [`tests/README.md`](../tests/README.md) ಇದನ್ನು ಹೇಗೆ ಚಲಾಯಿಸಬೇಕು ಎಂಬುದಕ್ಕಾಗಿ.

## ಹಿಂದಿನ ಪಾಠ

[ಏಜೆಂಟಿಕ್ ವಿನ್ಯಾಸ ಮಾದರಿಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು](../03-agentic-design-patterns/README.md)

## ಮುಂದಿನ ಪಾಠ

[ಏಜೆಂಟಿಕ್ RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->