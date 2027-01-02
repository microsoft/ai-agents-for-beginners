# Microsoft Agent Framework Workflow ಬಳಸಿ ಬಹು-ಏಜೆಂಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು

Microsoft Agent Framework ಬಳಸಿ ಬಹು-ಏಜೆಂಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ಮತ್ತು ನಿರ್ಮಿಸಲು ಈ ಟ್ಯುಟೋರಿಯಲ್ ನಿಮಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತದೆ. ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳ ಮೂಲ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಫ್ರೇಮ್‌ವರ್ಕ್‌ನ Workflow ಘಟಕದ ವಾಸ್ತುಶಿಲ್ಪವನ್ನು ಆಳವಾಗಿ ತಿಳಿದುಕೊಳ್ಳುತ್ತೇವೆ ಮತ್ತು ವಿವಿಧ ವರ್ಕ್‌ಫ್ಲೋ ಮಾದರಿಗಳಿಗಾಗಿ Python ಹಾಗೂ .NET ಎರಡರಲ್ಲೂ ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆಗಳನ್ನು ನೋಡುತ್ತೇವೆ.

### ಷರತ್ತುಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋಗಾಗಿ Microsoft Foundry ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಪಾಠ 8ರ ಷರತ್ತುಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋಗಾಗಿ Responses API, ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್ ಮತ್ತು ಮಾದರಿಯ ಅಂತರ್ನಿರ್ಮಿತ ಪರಿಕರಗಳನ್ನು ಬೆಂಬಲಿಸುವ ನಿಯೋಜನೆಯಿರುವ Foundry ಪ್ರಾಜೆಕ್ಟ್ ಅಗತ್ಯವಿದೆ. ಜೊತೆಗೆ, ಪಾವತಿಸಿದ **Bing Search ಮೂಲಕ ಗ್ರೌಂಡಿಂಗ್** ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ಸಂಪರ್ಕಿಸಲಾದ ಸಂಪನ್ಮೂಲವೂ ಅಗತ್ಯವಿದೆ. ಸೈನ್ ಇನ್ ಆಗಿರುವ ಗುರುತಿಗೆ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ **Foundry User** ಪಾತ್ರ ಮತ್ತು Bing ಸಂಪರ್ಕವನ್ನು ಬಳಸುವ ಅನುಮತಿ ಅಗತ್ಯವಿದೆ. ಸಂಪರ್ಕವನ್ನು ರಚಿಸಲು ಅಥವಾ ಬದಲಾಯಿಸಲು, **Foundry Project Manager** ಪಾತ್ರವಿರುವ ಪ್ರಾಜೆಕ್ಟ್ ನಿರ್ವಾಹಕರನ್ನು ಕೇಳಿ. Azure ಗೆ ಸೈನ್ ಇನ್ ಆಗಲು ಮತ್ತು ಸಂಪರ್ಕವನ್ನು ಹೊಂದಿಸಲು [ಕೋರ್ಸ್ ಸೆಟಪ್](../../../00-course-setup/README.md) ಅನುಸರಿಸಿ.

## 1\. ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

AI ಏಜೆಂಟ್ ಎನ್ನುವುದು ಸಾಮಾನ್ಯ ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿಯ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಮೀರಿದ ವ್ಯವಸ್ಥೆಯಾಗಿದೆ (LLM). ಇದು ತನ್ನ ಪರಿಸರವನ್ನು ಗ್ರಹಿಸಬಹುದು, ನಿರ್ಧಾರಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳಬಹುದು ಮತ್ತು ನಿರ್ದಿಷ್ಟ ಗುರಿಗಳನ್ನು ಸಾಧಿಸಲು ಕ್ರಮಗಳನ್ನು ಕೈಗೊಳ್ಳಬಹುದು. ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಯಲ್ಲಿ, ಒಂದೇ ಏಜೆಂಟ್‌ಗೆ ಮಾತ್ರ ಕಷ್ಟವಾಗುವ ಅಥವಾ ಅಸಾಧ್ಯವಾಗುವ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಇಂತಹ ಹಲವಾರು ಏಜೆಂಟ್‌ಗಳು ಸಹಕರಿಸುತ್ತವೆ.

### ಸಾಮಾನ್ಯ ಅಪ್ಲಿಕೇಶನ್ ಸನ್ನಿವೇಶಗಳು

  * **ಸಂಕೀರ್ಣ ಸಮಸ್ಯೆ ಪರಿಹಾರ**: ದೊಡ್ಡ ಕಾರ್ಯವನ್ನು (ಉದಾ., ಕಂಪನಿಯಾದ್ಯಂತ ನಡೆಯುವ ಕಾರ್ಯಕ್ರಮವನ್ನು ಯೋಜಿಸುವುದು) ವಿಶೇಷ ಪರಿಣತಿಯುಳ್ಳ ಏಜೆಂಟ್‌ಗಳು ನಿರ್ವಹಿಸುವ ಸಣ್ಣ ಉಪಕಾರ್ಯಗಳಾಗಿ ವಿಭಜಿಸುವುದು (ಉದಾ., ಬಜೆಟ್ ಏಜೆಂಟ್, ಲಾಜಿಸ್ಟಿಕ್ಸ್ ಏಜೆಂಟ್, ಮಾರ್ಕೆಟಿಂಗ್ ಏಜೆಂಟ್).
  * **ವರ್ಚುವಲ್ ಸಹಾಯಕರು**: ವೇಳಾಪಟ್ಟಿ ರೂಪಿಸುವುದು, ಸಂಶೋಧನೆ ಮತ್ತು ಬುಕಿಂಗ್‌ನಂತಹ ಕಾರ್ಯಗಳನ್ನು ಇತರ ವಿಶೇಷ ಏಜೆಂಟ್‌ಗಳಿಗೆ ವಹಿಸುವ ಮುಖ್ಯ ಸಹಾಯಕ ಏಜೆಂಟ್.
  * **ಸ್ವಯಂಚಾಲಿತ ವಿಷಯ ರಚನೆ**: ಒಂದು ಏಜೆಂಟ್ ವಿಷಯದ ಕರಡನ್ನು ಬರೆಯುವ, ಇನ್ನೊಂದು ಅದರ ನಿಖರತೆ ಮತ್ತು ಧಾಟಿಯನ್ನು ಪರಿಶೀಲಿಸುವ, ಮೂರನೆಯದು ಅದನ್ನು ಪ್ರಕಟಿಸುವ ವರ್ಕ್‌ಫ್ಲೋ.

### ಬಹು-ಏಜೆಂಟ್ ಮಾದರಿಗಳು

ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ಹಲವು ಮಾದರಿಗಳಲ್ಲಿ ಸಂಘಟಿಸಬಹುದು; ಅವು ಏಜೆಂಟ್‌ಗಳು ಹೇಗೆ ಪರಸ್ಪರ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತವೆ:

  * **ಕ್ರಮಬದ್ಧ**: ಏಜೆಂಟ್‌ಗಳು ಅಸೆಂಬ್ಲಿ ಲೈನ್‌ನಂತೆ ಪೂರ್ವನಿರ್ಧರಿತ ಕ್ರಮದಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ. ಒಂದು ಏಜೆಂಟ್‌ನ ಔಟ್‌ಪುಟ್ ಮುಂದಿನ ಏಜೆಂಟ್‌ನ ಇನ್‌ಪುಟ್ ಆಗುತ್ತದೆ.
  * **ಸಮಕಾಲೀನ**: ಏಜೆಂಟ್‌ಗಳು ಕಾರ್ಯದ ವಿಭಿನ್ನ ಭಾಗಗಳಲ್ಲಿ ಸಮಾನಾಂತರವಾಗಿ ಕೆಲಸ ಮಾಡುತ್ತವೆ ಮತ್ತು ಕೊನೆಯಲ್ಲಿ ಅವುಗಳ ಫಲಿತಾಂಶಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸಲಾಗುತ್ತದೆ.
  * **ಷರತ್ತುಬದ್ಧ**: ಏಜೆಂಟ್‌ನ ಔಟ್‌ಪುಟ್ ಆಧರಿಸಿ ವರ್ಕ್‌ಫ್ಲೋ ವಿಭಿನ್ನ ಮಾರ್ಗಗಳನ್ನು ಅನುಸರಿಸುತ್ತದೆ; ಇದು if-then-else ಹೇಳಿಕೆಯಂತಿದೆ.

## 2\. Microsoft Agent Framework Workflow ವಾಸ್ತುಶಿಲ್ಪ

Agent Framework‌ನ ವರ್ಕ್‌ಫ್ಲೋ ವ್ಯವಸ್ಥೆಯು ಬಹು ಏಜೆಂಟ್‌ಗಳ ನಡುವಿನ ಸಂಕೀರ್ಣ ಸಂವಹನಗಳನ್ನು ನಿರ್ವಹಿಸಲು ವಿನ್ಯಾಸಗೊಳಿಸಲಾದ ಸುಧಾರಿತ ಆರ್ಕೆಸ್ಟ್ರೇಶನ್ ಎಂಜಿನ್ ಆಗಿದೆ. ಇದು ಆಧರಿಸಿರುವುದು ಗ್ರಾಫ್-ಆಧಾರಿತ ವಾಸ್ತುಶಿಲ್ಪದ ಮೇಲೆ; ಅದು [Pregel-ಶೈಲಿಯ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಮಾದರಿ](https://kowshik.github.io/JPregel/pregel_paper.pdf)ಯನ್ನು ಬಳಸುತ್ತದೆ. ಇಲ್ಲಿ ಸಂಸ್ಕರಣೆ “ಸೂಪರ್‌ಸ್ಟೆಪ್‌ಗಳು” ಎಂದು ಕರೆಯಲಾಗುವ ಸಿಂಕ್ರೊನೈಸ್ ಮಾಡಿದ ಹಂತಗಳಲ್ಲಿ ನಡೆಯುತ್ತದೆ.

### ಮುಖ್ಯ ಘಟಕಗಳು

ವಾಸ್ತುಶಿಲ್ಪವು ಮೂರು ಮುಖ್ಯ ಭಾಗಗಳಿಂದ ಕೂಡಿದೆ:

1.  **ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು**: ಇವು ಮೂಲಭೂತ ಸಂಸ್ಕರಣಾ ಘಟಕಗಳಾಗಿವೆ. ನಮ್ಮ ಉದಾಹರಣೆಗಳಲ್ಲಿ, ಒಂದು `Agent` ಎಕ್ಸಿಕ್ಯೂಟರ್‌ನ ಒಂದು ವಿಧವಾಗಿದೆ. ಪ್ರತಿ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ನಲ್ಲಿ ಹಲವಾರು ಸಂದೇಶ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳು ಇರಬಹುದು; ಸ್ವೀಕರಿಸಿದ ಸಂದೇಶದ ಪ್ರಕಾರ ಅವು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಕರೆಯಲ್ಪಡುತ್ತವೆ.
2.  **ಎಡ್ಜ್‌ಗಳು**: ಇವು ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳ ನಡುವೆ ಸಂದೇಶಗಳು ಸಾಗುವ ಮಾರ್ಗವನ್ನು ನಿರ್ಧರಿಸುತ್ತವೆ. ಎಡ್ಜ್‌ಗಳಿಗೆ ಷರತ್ತುಗಳನ್ನು ಹೊಂದಿಸಬಹುದು; ಇದರಿಂದ ವರ್ಕ್‌ಫ್ಲೋ ಗ್ರಾಫ್ ಮೂಲಕ ಮಾಹಿತಿಯನ್ನು ಕ್ರಿಯಾತ್ಮಕವಾಗಿ ಮಾರ್ಗೀಕರಿಸಬಹುದು.
3.  **ವರ್ಕ್‌ಫ್ಲೋ**: ಈ ಘಟಕವು ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು, ಎಡ್ಜ್‌ಗಳು ಮತ್ತು ಒಟ್ಟಾರೆ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಹರಿವನ್ನು ನಿರ್ವಹಿಸಿ ಇಡೀ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ. ಸಂದೇಶಗಳನ್ನು ಸರಿಯಾದ ಕ್ರಮದಲ್ಲಿ ಸಂಸ್ಕರಿಸುವುದನ್ನು ಇದು ಖಚಿತಪಡಿಸುತ್ತದೆ ಮತ್ತು ವೀಕ್ಷಣೀಯತೆಗಾಗಿ ಈವೆಂಟ್‌ಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡುತ್ತದೆ.

*ವರ್ಕ್‌ಫ್ಲೋ ವ್ಯವಸ್ಥೆಯ ಮುಖ್ಯ ಘಟಕಗಳನ್ನು ತೋರಿಸುವ ರೇಖಾಚಿತ್ರ.*

ಈ ರಚನೆಯು ಕ್ರಮಬದ್ಧ ಸರಪಳಿಗಳು, ಫ್ಯಾನ್-ಔಟ್‌ನಂತಹ ಮೂಲಭೂತ ಮಾದರಿಗಳನ್ನು ಬಳಸಿಕೊಂಡು ದೃಢವಾದ ಮತ್ತು ವಿಸ್ತರಿಸಬಹುದಾದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಅನುವು ಮಾಡಿಕೊಡುತ್ತದೆ/ಸಮಾನಾಂತರ ಸಂಸ್ಕರಣೆಗಾಗಿ ಫ್ಯಾನ್-ಇನ್, ಮತ್ತು ಷರತ್ತುಬದ್ಧ ಹರಿವುಗಳಿಗಾಗಿ ಸ್ವಿಚ್-ಕೇಸ್ ತರ್ಕ.

## 3\. ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆಗಳು ಮತ್ತು ಕೋಡ್ ವಿಶ್ಲೇಷಣೆ

ಈಗ, ಫ್ರೇಮ್‌ವರ್ಕ್ ಬಳಸಿ ವಿವಿಧ ವರ್ಕ್‌ಫ್ಲೋ ಮಾದರಿಗಳನ್ನು ಹೇಗೆ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದು ಎಂಬುದನ್ನು ನೋಡೋಣ. ಪ್ರತಿ ಉದಾಹರಣೆಗೆ Python ಮತ್ತು .NET ಕೋಡ್ ಎರಡನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತೇವೆ.

### ಪ್ರಕರಣ 1: ಸರಳ ಕ್ರಮಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋ

ಇದು ಅತ್ಯಂತ ಸರಳ ಮಾದರಿ; ಇಲ್ಲಿ ಒಂದು ಏಜೆಂಟ್‌ನ ಔಟ್‌ಪುಟ್ ಅನ್ನು ನೇರವಾಗಿ ಮತ್ತೊಂದಕ್ಕೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ. ನಮ್ಮ ಸನ್ನಿವೇಶದಲ್ಲಿ, ಹೋಟೆಲ್‌ನ `FrontDesk` ಏಜೆಂಟ್ ಪ್ರಯಾಣದ ಶಿಫಾರಸನ್ನು ನೀಡುತ್ತದೆ; ನಂತರ ಅದನ್ನು `Concierge` ಏಜೆಂಟ್ ಪರಿಶೀಲಿಸುತ್ತದೆ.

*ಮೂಲ FrontDesk -\> Concierge ವರ್ಕ್‌ಫ್ಲೋದ ರೇಖಾಚಿತ್ರ.*

#### ಸನ್ನಿವೇಶದ ಹಿನ್ನೆಲೆ

ಒಬ್ಬ ಪ್ರಯಾಣಿಕ ಪ್ಯಾರಿಸ್‌ನಲ್ಲಿ ಭೇಟಿ ನೀಡಲು ಶಿಫಾರಸು ಕೇಳುತ್ತಾನೆ.

1.  ದಿ `FrontDesk` ಏಜೆಂಟ್ ಸಂಕ್ಷಿಪ್ತ ಉತ್ತರ ನೀಡುವಂತೆ ರೂಪಿಸಲಾಗಿದೆ; ಅದು ಲೂವ್ರ್ ವಸ್ತುಸಂಗ್ರಹಾಲಯಕ್ಕೆ ಭೇಟಿ ನೀಡಲು ಶಿಫಾರಸು ಮಾಡುತ್ತದೆ.
2.  ದಿ `Concierge` ಸ್ಥಳೀಯ ಅನುಭವಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡುವ ಏಜೆಂಟ್ ಈ ಶಿಫಾರಸನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. ಅದು ಶಿಫಾರಸನ್ನು ಪರಿಶೀಲಿಸಿ, ಹೆಚ್ಚು ಸ್ಥಳೀಯವಾದ ಮತ್ತು ಪ್ರವಾಸಿಗರ ದಟ್ಟಣೆ ಕಡಿಮೆ ಇರುವ ಪರ್ಯಾಯವನ್ನು ಸೂಚಿಸುತ್ತದೆ.

#### Python ಅನುಷ್ಠಾನದ ವಿಶ್ಲೇಷಣೆ

Python ಉದಾಹರಣೆಯಲ್ಲಿ, ಮೊದಲು ಎರಡು ಏಜೆಂಟ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ ರಚಿಸುತ್ತೇವೆ; ಪ್ರತಿಯೊಂದಕ್ಕೂ ನಿರ್ದಿಷ್ಟ ಸೂಚನೆಗಳಿರುತ್ತವೆ.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

ಮುಂದೆ, `WorkflowBuilder` ಅನ್ನು ಬಳಸಿ ಗ್ರಾಫ್ ನಿರ್ಮಿಸಲಾಗುತ್ತದೆ. ದಿ `front_desk_agent` ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ಪ್ರಾರಂಭಿಸಿ ತನ್ನ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು `reviewer_agent`ಗೆ ಕಳುಹಿಸುತ್ತದೆ. ವಿಮರ್ಶಕರ ಪ್ರತಿಕ್ರಿಯೆಯೇ ವರ್ಕ್‌ಫ್ಲೋದ ಔಟ್‌ಪುಟ್ ಆಗಿರುತ್ತದೆ.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

ಕೊನೆಗೆ, ಆರಂಭಿಕ ಬಳಕೆದಾರ ಪ್ರಾಂಪ್ಟ್‌ನೊಂದಿಗೆ ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗುತ್ತದೆ.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) ಅನುಷ್ಠಾನದ ವಿಶ್ಲೇಷಣೆ

.NET ಅನುಷ್ಠಾನವು ಬಹುತೇಕ ಇದೇ ತರ್ಕವನ್ನು ಅನುಸರಿಸುತ್ತದೆ. ಮೊದಲು, ಏಜೆಂಟ್‌ಗಳ ಹೆಸರುಗಳು ಮತ್ತು ಸೂಚನೆಗಳಿಗಾಗಿ ಸ್ಥಿರಾಂಕಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲಾಗುತ್ತದೆ.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET ಏಜೆಂಟ್‌ಗಳು Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನಿಂದ ಮಾದರಿ-ಆಧಾರಿತ Responses ಕ್ಲೈಂಟ್ ಅನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ. `WorkflowBuilder` ಮುಂಭಾಗದ ಮೇಜಿನ ಶಿಫಾರಸನ್ನು ವಿಮರ್ಶಕರಿಗೆ ಕಳುಹಿಸುತ್ತದೆ.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

ನಂತರ ಬಳಕೆದಾರರ ಸಂದೇಶದೊಂದಿಗೆ ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ರನ್ ಮಾಡಲಾಗುತ್ತದೆ ಮತ್ತು ಫಲಿತಾಂಶಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಮೂಲಕ ಹಿಂತಿರುಗಿಸಲಾಗುತ್ತದೆ.

### ಪ್ರಕರಣ 2: ಬಹು-ಹಂತದ ಕ್ರಮಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋ

ಈ ಮಾದರಿಯು ಮೂಲ ಕ್ರಮಕ್ಕೆ ಇನ್ನಷ್ಟು ಏಜೆಂಟ್‌ಗಳನ್ನು ಸೇರಿಸುತ್ತದೆ. ಹಲವು ಹಂತಗಳ ಪರಿಷ್ಕರಣೆ ಅಥವಾ ರೂಪಾಂತರ ಅಗತ್ಯವಿರುವ ಪ್ರಕ್ರಿಯೆಗಳಿಗೆ ಇದು ಸೂಕ್ತವಾಗಿದೆ.

#### ಸನ್ನಿವೇಶದ ಹಿನ್ನೆಲೆ

ಒಬ್ಬ ಬಳಕೆದಾರ ಕೋಣೆಯ ವಿವರಣೆ ಅಥವಾ ಚಿತ್ರದ ಆಧಾರದ ಮೇಲೆ ಪೀಠೋಪಕರಣಗಳ ಬೆಲೆಪಟ್ಟಿಯನ್ನು ಕೇಳುತ್ತಾನೆ.

1.  **Sales-Agent**: ಪೀಠೋಪಕರಣಗಳ ವಸ್ತುಗಳನ್ನು ಗುರುತಿಸಿ ಪಟ್ಟಿಯನ್ನು ರಚಿಸುತ್ತದೆ.
2.  **Price-Agent**: ವಸ್ತುಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆದು, ಕಡಿಮೆ, ಮಧ್ಯಮ ಮತ್ತು ಉನ್ನತ ದರ್ಜೆಯ ಆಯ್ಕೆಗಳನ್ನು ಒಳಗೊಂಡ ವಿವರವಾದ ಬೆಲೆ ವಿಭಜನೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ.
3.  **Quote-Agent**: ಬೆಲೆಗಳನ್ನು ಸೇರಿಸಿದ ಪಟ್ಟಿಯನ್ನು ಪಡೆದು, Markdown ನಲ್ಲಿ ಅಧಿಕೃತ ಬೆಲೆಪಟ್ಟಿ ದಾಖಲೆಯಾಗಿ ರೂಪಿಸುತ್ತದೆ.

*Sales -\> Price -\> Quote ವರ್ಕ್‌ಫ್ಲೋದ ರೇಖಾಚಿತ್ರ.*

#### Python ಅನುಷ್ಠಾನದ ವಿಶ್ಲೇಷಣೆ

ವಿಶೇಷ ಪಾತ್ರವಿರುವ ಮೂರು ಏಜೆಂಟ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲಾಗಿದೆ. ಸರಪಳಿ ನಿರ್ಮಿಸಲು ವರ್ಕ್‌ಫ್ಲೋವನ್ನು `add_edge` ಬಳಸಿ ರಚಿಸಲಾಗುತ್ತದೆ: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

ಇನ್‌ಪುಟ್ ಕೋಣೆಯ ಪಠ್ಯ ವಿವರಣೆಯಾಗಿರುತ್ತದೆ. ಪ್ರತಿ ಏಜೆಂಟ್ ತನ್ನ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಮುಂದಿನ ಏಜೆಂಟ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ. Quote ಏಜೆಂಟ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಯೇ ವರ್ಕ್‌ಫ್ಲೋದ ಔಟ್‌ಪುಟ್ ಆಗಿರುತ್ತದೆ.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) ಅನುಷ್ಠಾನದ ವಿಶ್ಲೇಷಣೆ

.NET ಉದಾಹರಣೆಯು Python ಆವೃತ್ತಿಯನ್ನೇ ಹೋಲುತ್ತದೆ. ಮೂರು ಏಜೆಂಟ್‌ಗಳನ್ನು (`salesAgent`, `priceAgent`, `quoteAgent`) ರಚಿಸಲಾಗುತ್ತದೆ. ದಿ `WorkflowBuilder` ಅವುಗಳನ್ನು ಕ್ರಮವಾಗಿ ಜೋಡಿಸುತ್ತದೆ.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

ಬಳಕೆದಾರರ ಸಂದೇಶವನ್ನು ಚಿತ್ರದ ಡೇಟಾ ಮತ್ತು (ಬೈಟ್‌ಗಳಾಗಿ) ಹಾಗೂ ಪಠ್ಯ ಪ್ರಾಂಪ್ಟ್ ಎರಡನ್ನೂ ಒಳಗೊಂಡಂತೆ ರಚಿಸಲಾಗುತ್ತದೆ. ದಿ `InProcessExecution.RunStreamingAsync` ವಿಧಾನವು ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ ಮತ್ತು ಸ್ಟ್ರೀಮ್‌ನಿಂದ ಅಂತಿಮ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಪಡೆಯಲಾಗುತ್ತದೆ.

### ಪ್ರಕರಣ 3: ಸಮಕಾಲೀನ ವರ್ಕ್‌ಫ್ಲೋ

ಸಮಯ ಉಳಿಸಲು ಕಾರ್ಯಗಳನ್ನು ಒಂದೇ ಸಮಯದಲ್ಲಿ ನಿರ್ವಹಿಸಬಹುದಾದಾಗ ಈ ಮಾದರಿಯನ್ನು ಬಳಸಲಾಗುತ್ತದೆ. ಇದರಲ್ಲಿ ಅನೇಕ ಏಜೆಂಟ್‌ಗಳಿಗೆ “ಫ್ಯಾನ್-ಔಟ್” ಮಾಡಿ, ಫಲಿತಾಂಶಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸಲು “ಫ್ಯಾನ್-ಇನ್” ಮಾಡಲಾಗುತ್ತದೆ.

#### ಸನ್ನಿವೇಶದ ಹಿನ್ನೆಲೆ

ಒಬ್ಬ ಬಳಕೆದಾರ ಸಿಯಾಟಲ್ ಪ್ರವಾಸವನ್ನು ಯೋಜಿಸಲು ಕೇಳುತ್ತಾನೆ.

1.  **Dispatcher (ಫ್ಯಾನ್-ಔಟ್)**: ಬಳಕೆದಾರರ ವಿನಂತಿಯನ್ನು ಎರಡು ಏಜೆಂಟ್‌ಗಳಿಗೆ ಒಂದೇ ಸಮಯದಲ್ಲಿ ಕಳುಹಿಸಲಾಗುತ್ತದೆ.
2.  **Researcher-Agent**: ಡಿಸೆಂಬರ್‌ನಲ್ಲಿ ಸಿಯಾಟಲ್ ಪ್ರವಾಸಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಆಕರ್ಷಣೆಗಳು, ಹವಾಮಾನ ಮತ್ತು ಪ್ರಮುಖ ಅಂಶಗಳ ಬಗ್ಗೆ ಸಂಶೋಧಿಸುತ್ತದೆ.
3.  **Plan-Agent**: ದಿನದಿಂದ ದಿನಕ್ಕೆ ವಿವರವಾದ ಪ್ರಯಾಣದ ವೇಳಾಪಟ್ಟಿಯನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ರಚಿಸುತ್ತದೆ.
4.  **Aggregator (ಫ್ಯಾನ್-ಇನ್)**: ಸಂಶೋಧಕ ಮತ್ತು ಯೋಜಕ ಎರಡರ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಸಂಗ್ರಹಿಸಿ ಅಂತಿಮ ಫಲಿತಾಂಶವಾಗಿ ಒಟ್ಟಿಗೆ ಒದಗಿಸಲಾಗುತ್ತದೆ.

*ಸಮಕಾಲೀನ Researcher ಮತ್ತು Planner ವರ್ಕ್‌ಫ್ಲೋದ ರೇಖಾಚಿತ್ರ.*

#### Python ಅನುಷ್ಠಾನದ ವಿಶ್ಲೇಷಣೆ

ನೋಟ್‌ಬುಕ್ ಒಂದು `InputDispatcher` ಎಕ್ಸಿಕ್ಯೂಟರ್ ಅನ್ನು ಬಳಸಿ ಅದೇ ವಿನಂತಿಯನ್ನು ಎರಡೂ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಕಳುಹಿಸುತ್ತದೆ. `WorkflowBuilder` ನಂತರ ಆ ಸಂದೇಶವನ್ನು ಫ್ಯಾನ್-ಔಟ್ ಮಾಡಿ, ಎರಡೂ ಏಜೆಂಟ್‌ಗಳನ್ನು ಔಟ್‌ಪುಟ್ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳಾಗಿ ಗುರುತಿಸುತ್ತದೆ:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

ಎರಡೂ ಏಜೆಂಟ್‌ಗಳು ಮೂಲ ವಿನಂತಿಯನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ಪಡೆಯುತ್ತವೆ. ಯೋಜಕ ಆ ವಿನಂತಿಯಿಂದ ಪ್ರಯಾಣದ ವೇಳಾಪಟ್ಟಿಯನ್ನು ರಚಿಸುತ್ತದೆ; ಈ ಗ್ರಾಫ್‌ನಲ್ಲಿ ಅದು ಸಂಶೋಧಕರ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಬಳಸಲು ಸಾಧ್ಯವಿಲ್ಲ. ಪ್ರತಿ ಉತ್ತರವನ್ನು ಅದರ `event.executor_id`ಎಂದು ಗುರುತಿಸಲು ವರ್ಕ್‌ಫ್ಲೋದ ಔಟ್‌ಪುಟ್ ಈವೆಂಟ್‌ಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡಿ; ಪೂರ್ಣಗೊಳ್ಳುವ ಕ್ರಮ ಬದಲಾಗಬಹುದು, ಆದ್ದರಿಂದ ಪ್ರತಿಕ್ರಿಯೆಯ ಸ್ಥಾನಕ್ಕೆ ಅರ್ಥವನ್ನು ಜೋಡಿಸಬೇಡಿ.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

ಯೋಜಕನು ಸಂಶೋಧಕರ ಸಂಶೋಧನೆಗಳನ್ನು ಬಳಸಬೇಕಾದರೆ, ಫ್ಯಾನ್-ಔಟ್ ಬದಲಿಗೆ ಕ್ರಮಬದ್ಧ ಎಡ್ಜ್ ಬಳಸಿ:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ಕ್ರಮಬದ್ಧ ಗ್ರಾಫ್‌ನಲ್ಲಿ, ಯೋಜಕ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಮೊದಲು ಸಂಶೋಧಕರ ಔಟ್‌ಪುಟ್ ಯೋಜಕನಿಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ. ಈ ಮಾದರಿಗಾಗಿ [ಕ್ರಮಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋ ಉದಾಹರಣೆ](#case-2-multi-step-sequential-workflow) ನೋಡಿ.

#### .NET (C\#) ಅನುಷ್ಠಾನದ ವಿಶ್ಲೇಷಣೆ

.NET ನಲ್ಲಿ, ಈ ಮಾದರಿಗೆ ಹೆಚ್ಚು ಸ್ಪಷ್ಟವಾದ ವ್ಯಾಖ್ಯಾನ ಅಗತ್ಯವಿದೆ. ಫ್ಯಾನ್-ಔಟ್ ಮತ್ತು ಫ್ಯಾನ್-ಇನ್ ತರ್ಕವನ್ನು ನಿರ್ವಹಿಸಲು ಕಸ್ಟಮ್ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳನ್ನು (`ConcurrentStartExecutor` ಮತ್ತು `ConcurrentAggregationExecutor`) ರಚಿಸಲಾಗುತ್ತದೆ.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

ದಿ `WorkflowBuilder` ನಂತರ `AddFanOutEdge` ಮತ್ತು `AddFanInBarrierEdge` ಬಳಸಿ ಈ ಕಸ್ಟಮ್ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು ಹಾಗೂ ಏಜೆಂಟ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ಗ್ರಾಫ್ ಅನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ಪ್ರಕರಣ 4: ಷರತ್ತುಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋ

ಷರತ್ತುಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋಗಳು ಶಾಖಾ ತರ್ಕವನ್ನು ಪರಿಚಯಿಸುತ್ತವೆ; ಮಧ್ಯಂತರ ಫಲಿತಾಂಶಗಳ ಆಧಾರದ ಮೇಲೆ ವ್ಯವಸ್ಥೆಯು ವಿಭಿನ್ನ ಮಾರ್ಗಗಳನ್ನು ಅನುಸರಿಸಲು ಇದು ಅನುವು ಮಾಡಿಕೊಡುತ್ತದೆ.

#### ಸನ್ನಿವೇಶದ ಹಿನ್ನೆಲೆ

ಈ ವರ್ಕ್‌ಫ್ಲೋ ತಾಂತ್ರಿಕ ಟ್ಯುಟೋರಿಯಲ್ ರಚನೆ ಮತ್ತು ಪ್ರಕಟಣೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸುತ್ತದೆ.

1.  **Evangelist-Agent**: ಒದಗಿಸಿದ ರೂಪರೇಖೆ ಮತ್ತು URL ಗಳ ಆಧಾರದ ಮೇಲೆ ಟ್ಯುಟೋರಿಯಲ್‌ನ ಕರಡನ್ನು ಬರೆಯುತ್ತದೆ.
2.  **ContentReviewer-Agent**: ಕರಡನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಪದಗಳ ಸಂಖ್ಯೆ 200 ಕ್ಕಿಂತ ಹೆಚ್ಚಿದೆಯೇ ಎಂದು ಇದು ಪರಿಶೀಲಿಸುತ್ತದೆ.
3.  **ಷರತ್ತುಬದ್ಧ ಶಾಖೆ**:
      * **ಅನುಮೋದಿಸಿದರೆ (`Yes`)**: ವರ್ಕ್‌ಫ್ಲೋ ಮುಂದುವರಿದು `Publisher-Agent`.
      * **ತಿರಸ್ಕರಿಸಿದರೆ (`No`)**: ವರ್ಕ್‌ಫ್ಲೋ ನಿಲ್ಲುತ್ತದೆ ಮತ್ತು ತಿರಸ್ಕಾರದ ಕಾರಣವನ್ನು ಔಟ್‌ಪುಟ್ ಮಾಡುತ್ತದೆ.
4.  **Publisher-Agent**: ಕರಡು ಅನುಮೋದನೆಯಾದರೆ, ಈ ಏಜೆಂಟ್ ವಿಷಯವನ್ನು Markdown ಫೈಲ್‌ಗೆ ಉಳಿಸುತ್ತದೆ.

#### Python ಅನುಷ್ಠಾನದ ವಿಶ್ಲೇಷಣೆ

ಈ ಉದಾಹರಣೆಯಲ್ಲಿ ಕಸ್ಟಮ್ ಫಂಕ್ಷನ್ ಒಂದನ್ನು ಬಳಸಲಾಗುತ್ತದೆ; `select_targets`ಇದು ಷರತ್ತುಬದ್ಧ ತರ್ಕವನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತದೆ. ಈ ಫಂಕ್ಷನ್ ಅನ್ನು `add_multi_selection_edge_group` ಗೆ ರವಾನಿಸಿ, `review_result` ವಿಮರ್ಶಕರ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿರುವ ಫೀಲ್ಡ್ ಆಧರಿಸಿ ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ನಿರ್ದೇಶಿಸುತ್ತದೆ.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

ಈ ರೀತಿಯ ಕಸ್ಟಮ್ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳನ್ನು `to_reviewer_result` ಏಜೆಂಟ್‌ಗಳ JSON ಔಟ್‌ಪುಟ್ ಅನ್ನು ಪಾರ್ಸ್ ಮಾಡಿ, ಆಯ್ಕೆ ಫಂಕ್ಷನ್ ಪರಿಶೀಲಿಸಬಹುದಾದ ಬಲವಾದ ಪ್ರಕಾರ-ನಿರ್ದಿಷ್ಟ ವಸ್ತುಗಳಾಗಿ ಪರಿವರ್ತಿಸಲು ಬಳಸಲಾಗುತ್ತದೆ.

#### .NET (C\#) ಅನುಷ್ಠಾನದ ವಿಶ್ಲೇಷಣೆ

.NET ನಲ್ಲಿ, ಕರಡು ರಚಿಸುವ ಏಜೆಂಟ್ ಪ್ರಾಜೆಕ್ಟ್‌ನ Grounding with Bing Search ಸಂಪರ್ಕವನ್ನು ಬಳಸುತ್ತದೆ. ವಿಮರ್ಶಕರ ರಚನಾತ್ಮಕ ಪ್ರತಿಕ್ರಿಯೆಯು `ReviewResult`ಆಗುತ್ತದೆ; ಪ್ರಕಾರ-ನಿರ್ದಿಷ್ಟ ಎಡ್ಜ್ ಷರತ್ತುಗಳು Code Interpreter publisher ಅಥವಾ ಪರಿಷ್ಕರಣೆ ಸೂಚನೆಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತವೆ.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

ಕೇವಲ `Yes` ತಲುಪುತ್ತದೆ `publishExecutor`; `No` ಪರಿಷ್ಕರಣೆಗಾಗಿ ಕಾರಣ ಮತ್ತು ಕರಡನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ವಿಮರ್ಶಕ ಎಕ್ಸಿಕ್ಯೂಟರ್ ಬೇರೆ ಯಾವುದೇ ಮೌಲ್ಯವನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.

## ತೀರ್ಮಾನ

Microsoft Agent Framework Workflow ಸಂಕೀರ್ಣ ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ಸಂಯೋಜಿಸಲು ದೃಢವಾದ ಮತ್ತು ಹೊಂದಿಕೊಳ್ಳುವ ಅಡಿಪಾಯವನ್ನು ಒದಗಿಸುತ್ತದೆ. ಇದರ ಗ್ರಾಫ್-ಆಧಾರಿತ ವಾಸ್ತುಶಿಲ್ಪ ಮತ್ತು ಮುಖ್ಯ ಘಟಕಗಳನ್ನು ಬಳಸಿಕೊಂಡು, ಡೆವಲಪರ್‌ಗಳು Python ಮತ್ತು .NET ಎರಡರಲ್ಲೂ ಅತ್ಯಾಧುನಿಕ ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸಿ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದು. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸರಳ ಕ್ರಮಬದ್ಧ ಸಂಸ್ಕರಣೆ, ಸಮಾನಾಂತರ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಅಥವಾ ಕ್ರಿಯಾತ್ಮಕ ಷರತ್ತುಬದ್ಧ ತರ್ಕ ಬೇಕಿದ್ದರೂ, ಶಕ್ತಿಶಾಲಿ, ವಿಸ್ತರಿಸಬಹುದಾದ ಮತ್ತು ಪ್ರಕಾರ-ಸುರಕ್ಷಿತ AI-ಚಾಲಿತ ಪರಿಹಾರಗಳನ್ನು ನಿರ್ಮಿಸಲು ಈ ಫ್ರೇಮ್‌ವರ್ಕ್ ಅಗತ್ಯ ಪರಿಕರಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->