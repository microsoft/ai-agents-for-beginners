# Microsoft Agent Framework Workflow ಬಳಸಿ ಬಹು-ಏಜೆಂಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು

Microsoft Agent Framework ಬಳಸಿ ಬಹು-ಏಜೆಂಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ಮತ್ತು ನಿರ್ಮಿಸಲು ಈ ಟ್ಯುಟೋರಿಯಲ್ ನಿಮಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತದೆ. ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳ ಮೂಲ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಅನ್ವೇಷಿಸುತ್ತೇವೆ, ಫ್ರೇಮ್‌ವರ್ಕ್‌ನ Workflow ಘಟಕದ ವಾಸ್ತುಶಿಲ್ಪವನ್ನು ವಿವರವಾಗಿ ಪರಿಶೀಲಿಸುತ್ತೇವೆ ಮತ್ತು ವಿಭಿನ್ನ ವರ್ಕ್‌ಫ್ಲೋ ಮಾದರಿಗಳಿಗಾಗಿ Python ಮತ್ತು .NET ಎರಡರಲ್ಲಿಯೂ ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆಗಳನ್ನು ನೋಡುತ್ತೇವೆ.

### ಷರತ್ತುಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋಗಾಗಿ Microsoft Foundry ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

Lesson 8 ರ ಷರತ್ತುಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋಗಾಗಿ Responses API, ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್ ಮತ್ತು ಮಾದರಿಯ ಅಂತರ್ನಿರ್ಮಿತ ಸಾಧನಗಳನ್ನು ಬೆಂಬಲಿಸುವ ನಿಯೋಜನೆಯುಳ್ಳ Foundry ಪ್ರಾಜೆಕ್ಟ್ ಅಗತ್ಯವಿದೆ. ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ಸಂಪರ್ಕಗೊಂಡಿರುವ ಪಾವತಿಸಿದ **Grounding with Bing Search** ಸಂಪನ್ಮೂಲವೂ ಅಗತ್ಯವಿದೆ. ಸೈನ್ ಇನ್ ಆಗಿರುವ ಗುರುತಿಗೆ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ **Foundry User** ಪಾತ್ರ ಮತ್ತು Bing ಸಂಪರ್ಕವನ್ನು ಬಳಸುವ ಅನುಮತಿ ಇರಬೇಕು. ಸಂಪರ್ಕವನ್ನು ರಚಿಸಲು ಅಥವಾ ಬದಲಾಯಿಸಲು **Foundry Project Manager** ಪಾತ್ರವಿರುವ ಪ್ರಾಜೆಕ್ಟ್ ನಿರ್ವಾಹಕರನ್ನು ಕೇಳಿ. Azure ಸೈನ್-ಇನ್ ಮತ್ತು ಸಂಪರ್ಕದ ಸೆಟಪ್‌ಗಾಗಿ [Course Setup](../../../00-course-setup/README.md) ಅನುಸರಿಸಿ.

## 1\. ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

AI ಏಜೆಂಟ್ ಎಂದರೆ ಸಾಮಾನ್ಯ ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿಯ (LLM) ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಮೀರಿದ ವ್ಯವಸ್ಥೆ. ಇದು ತನ್ನ ಪರಿಸರವನ್ನು ಗ್ರಹಿಸಬಹುದು, ನಿರ್ಧಾರಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳಬಹುದು ಮತ್ತು ನಿರ್ದಿಷ್ಟ ಗುರಿಗಳನ್ನು ಸಾಧಿಸಲು ಕ್ರಮಗಳನ್ನು ಕೈಗೊಳ್ಳಬಹುದು. ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಯಲ್ಲಿ, ಒಬ್ಬ ಏಜೆಂಟ್‌ಗೆ ಮಾತ್ರ ನಿಭಾಯಿಸಲು ಕಷ್ಟಕರವಾದ ಅಥವಾ ಅಸಾಧ್ಯವಾದ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಹಲವು ಏಜೆಂಟ್‌ಗಳು ಒಟ್ಟಾಗಿ ಕೆಲಸ ಮಾಡುತ್ತವೆ.

### ಸಾಮಾನ್ಯ ಅಪ್ಲಿಕೇಶನ್ ಸನ್ನಿವೇಶಗಳು

  * **ಸಂಕೀರ್ಣ ಸಮಸ್ಯೆ ಪರಿಹಾರ**: ದೊಡ್ಡ ಕಾರ್ಯವೊಂದನ್ನು (ಉದಾ., ಕಂಪನಿಯಾದ್ಯಂತ ನಡೆಯುವ ಕಾರ್ಯಕ್ರಮವನ್ನು ಯೋಜಿಸುವುದು) ಸಣ್ಣ ಉಪಕಾರ್ಯಗಳಾಗಿ ವಿಭಜಿಸಿ, ಅವುಗಳನ್ನು ವಿಶೇಷ ಏಜೆಂಟ್‌ಗಳಿಗೆ (ಉದಾ., ಬಜೆಟ್ ಏಜೆಂಟ್, ಲಾಜಿಸ್ಟಿಕ್ಸ್ ಏಜೆಂಟ್, ಮಾರ್ಕೆಟಿಂಗ್ ಏಜೆಂಟ್) ವಹಿಸುವುದು.
  * **ವರ್ಚುವಲ್ ಸಹಾಯಕರು**: ವೇಳಾಪಟ್ಟಿ ರೂಪಿಸುವುದು, ಸಂಶೋಧನೆ ಮತ್ತು ಬುಕಿಂಗ್‌ನಂತಹ ಕಾರ್ಯಗಳನ್ನು ಇತರ ವಿಶೇಷ ಏಜೆಂಟ್‌ಗಳಿಗೆ ವಹಿಸುವ ಮುಖ್ಯ ಸಹಾಯಕ ಏಜೆಂಟ್.
  * **ಸ್ವಯಂಚಾಲಿತ ವಿಷಯ ರಚನೆ**: ಒಂದು ಏಜೆಂಟ್ ವಿಷಯದ ಕರಡನ್ನು ಬರೆಯುತ್ತದೆ, ಇನ್ನೊಂದು ನಿಖರತೆ ಮತ್ತು ಧಾಟಿಗಾಗಿ ಅದನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ, ಮತ್ತು ಮೂರನೆಯದು ಅದನ್ನು ಪ್ರಕಟಿಸುತ್ತದೆ.

### ಬಹು-ಏಜೆಂಟ್ ಮಾದರಿಗಳು

ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ಹಲವು ಮಾದರಿಗಳಲ್ಲಿ ಸಂಘಟಿಸಬಹುದು; ಈ ಮಾದರಿಗಳೇ ಅವು ಪರಸ್ಪರ ಹೇಗೆ ಸಂವಹನ ನಡೆಸುತ್ತವೆ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತವೆ:

  * **ಕ್ರಮಾನುಗತ**: ಅಸೆಂಬ್ಲಿ ಲೈನ್‌ನಂತೆ, ಏಜೆಂಟ್‌ಗಳು ಪೂರ್ವನಿರ್ಧರಿತ ಕ್ರಮದಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತವೆ. ಒಂದು ಏಜೆಂಟ್‌ನ ಔಟ್‌ಪುಟ್ ಮುಂದಿನ ಏಜೆಂಟ್‌ನ ಇನ್‌ಪುಟ್ ಆಗುತ್ತದೆ.
  * **ಏಕಕಾಲೀನ**: ಕಾರ್ಯದ ವಿಭಿನ್ನ ಭಾಗಗಳ ಮೇಲೆ ಏಜೆಂಟ್‌ಗಳು ಸಮಾನಾಂತರವಾಗಿ ಕೆಲಸ ಮಾಡುತ್ತವೆ ಮತ್ತು ಕೊನೆಯಲ್ಲಿ ಅವುಗಳ ಫಲಿತಾಂಶಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸಲಾಗುತ್ತದೆ.
  * **ಷರತ್ತುಬದ್ಧ**: ಏಜೆಂಟ್‌ನ ಔಟ್‌ಪುಟ್ ಆಧರಿಸಿ ವರ್ಕ್‌ಫ್ಲೋ ವಿಭಿನ್ನ ಮಾರ್ಗಗಳನ್ನು ಅನುಸರಿಸುತ್ತದೆ; ಇದು if-then-else ಹೇಳಿಕೆಯಂತಿರುತ್ತದೆ.

## 2\. Microsoft Agent Framework Workflow ವಾಸ್ತುಶಿಲ್ಪ

Agent Framework ನ ವರ್ಕ್‌ಫ್ಲೋ ವ್ಯವಸ್ಥೆಯು ಬಹು ಏಜೆಂಟ್‌ಗಳ ನಡುವಿನ ಸಂಕೀರ್ಣ ಸಂವಹನಗಳನ್ನು ನಿರ್ವಹಿಸಲು ವಿನ್ಯಾಸಗೊಳಿಸಲಾದ ಸುಧಾರಿತ ಆರ್ಕೆಸ್ಟ್ರೇಶನ್ ಎಂಜಿನ್ ಆಗಿದೆ. ಇದು ಗ್ರಾಫ್ ಆಧಾರಿತ ವಾಸ್ತುಶಿಲ್ಪವನ್ನು ಹೊಂದಿದ್ದು, [Pregel-ಶೈಲಿಯ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಮಾದರಿ](https://kowshik.github.io/JPregel/pregel_paper.pdf)ಯನ್ನು ಬಳಸುತ್ತದೆ. ಇದರಲ್ಲಿ "ಸೂಪರ್‌ಸ್ಟೆಪ್‌ಗಳು" ಎಂದು ಕರೆಯುವ ಸಿಂಕ್ರೊನೈಸ್ ಮಾಡಿದ ಹಂತಗಳಲ್ಲಿ ಪ್ರಕ್ರಿಯೆ ನಡೆಯುತ್ತದೆ.

### ಪ್ರಮುಖ ಘಟಕಗಳು

ವಾಸ್ತುಶಿಲ್ಪವು ಮೂರು ಮುಖ್ಯ ಭಾಗಗಳಿಂದ ಕೂಡಿದೆ:

1.  **ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು**: ಇವು ಮೂಲಭೂತ ಸಂಸ್ಕರಣಾ ಘಟಕಗಳಾಗಿವೆ. ನಮ್ಮ ಉದಾಹರಣೆಗಳಲ್ಲಿ, `Agent` ಎಂಬುದು ಒಂದು ರೀತಿಯ ಎಕ್ಸಿಕ್ಯೂಟರ್ ಆಗಿದೆ. ಪ್ರತಿಯೊಂದು ಎಕ್ಸಿಕ್ಯೂಟರ್ ಅನೇಕ ಸಂದೇಶ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು ಹೊಂದಿರಬಹುದು; ಸ್ವೀಕರಿಸಿದ ಸಂದೇಶದ ಪ್ರಕಾರವನ್ನು ಆಧರಿಸಿ ಅವು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಚಾಲನೆಯಾಗುತ್ತವೆ.
2.  **ಎಡ್ಜ್‌ಗಳು**: ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳ ನಡುವೆ ಸಂದೇಶಗಳು ಸಾಗುವ ಮಾರ್ಗವನ್ನು ಇವು ನಿರ್ಧರಿಸುತ್ತವೆ. ಎಡ್ಜ್‌ಗಳಿಗೆ ಷರತ್ತುಗಳನ್ನು ಸೇರಿಸಬಹುದು; ಇದರಿಂದ ವರ್ಕ್‌ಫ್ಲೋ ಗ್ರಾಫ್ ಮೂಲಕ ಮಾಹಿತಿಯನ್ನು ಕ್ರಿಯಾತ್ಮಕವಾಗಿ ಮಾರ್ಗೀಕರಿಸಬಹುದು.
3.  **ವರ್ಕ್‌ಫ್ಲೋ**: ಈ ಘಟಕವು ಸಂಪೂರ್ಣ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ; ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು, ಎಡ್ಜ್‌ಗಳು ಮತ್ತು ಒಟ್ಟಾರೆ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಹರಿವನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ. ಸಂದೇಶಗಳನ್ನು ಸರಿಯಾದ ಕ್ರಮದಲ್ಲಿ ಸಂಸ್ಕರಿಸುವುದನ್ನು ಖಚಿತಪಡಿಸುತ್ತದೆ ಮತ್ತು ಗಮನಿಸಬಹುದಾದ ಘಟನೆಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡುತ್ತದೆ.

*ವರ್ಕ್‌ಫ್ಲೋ ವ್ಯವಸ್ಥೆಯ ಪ್ರಮುಖ ಘಟಕಗಳನ್ನು ತೋರಿಸುವ ರೇಖಾಚಿತ್ರ.*

ಈ ರಚನೆಯು ಕ್ರಮಾನುಗತ ಸರಪಳಿಗಳು, ಸಮಾನಾಂತರ ಸಂಸ್ಕರಣೆಗೆ fan-out/fan-in, ಮತ್ತು ಷರತ್ತುಬದ್ಧ ಹರಿವುಗಳಿಗೆ switch-case ತರ್ಕದಂತಹ ಮೂಲಭೂತ ಮಾದರಿಗಳನ್ನು ಬಳಸಿಕೊಂಡು ದೃಢವಾದ ಮತ್ತು ವಿಸ್ತರಿಸಬಹುದಾದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಅನುವು ಮಾಡಿಕೊಡುತ್ತದೆ.

## 3\. ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆಗಳು ಮತ್ತು ಕೋಡ್ ವಿಶ್ಲೇಷಣೆ

ಈಗ, ಫ್ರೇಮ್‌ವರ್ಕ್ ಬಳಸಿ ವಿಭಿನ್ನ ವರ್ಕ್‌ಫ್ಲೋ ಮಾದರಿಗಳನ್ನು ಹೇಗೆ ಅಳವಡಿಸಬಹುದು ಎಂದು ನೋಡೋಣ. ಪ್ರತಿ ಉದಾಹರಣೆಗಾಗಿ Python ಮತ್ತು .NET ಎರಡರ ಕೋಡ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತೇವೆ.

### ಪ್ರಕರಣ 1: ಮೂಲಭೂತ ಕ್ರಮಾನುಗತ ವರ್ಕ್‌ಫ್ಲೋ

ಇದು ಅತ್ಯಂತ ಸರಳ ಮಾದರಿ; ಇದರಲ್ಲಿ ಒಂದು ಏಜೆಂಟ್‌ನ ಔಟ್‌ಪುಟ್ ಅನ್ನು ನೇರವಾಗಿ ಮತ್ತೊಂದಕ್ಕೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ. ನಮ್ಮ ಸನ್ನಿವೇಶದಲ್ಲಿ, ಹೋಟೆಲ್ `FrontDesk` ಏಜೆಂಟ್ ಪ್ರಯಾಣದ ಶಿಫಾರಸನ್ನು ನೀಡುತ್ತದೆ ಮತ್ತು ಅದನ್ನು `Concierge` ಏಜೆಂಟ್ ಪರಿಶೀಲಿಸುತ್ತದೆ.

*ಮೂಲಭೂತ FrontDesk -\> Concierge ವರ್ಕ್‌ಫ್ಲೋದ ರೇಖಾಚಿತ್ರ.*

#### ಸನ್ನಿವೇಶದ ಹಿನ್ನೆಲೆ

ಒಬ್ಬ ಪ್ರಯಾಣಿಕ ಪ್ಯಾರಿಸ್‌ನಲ್ಲಿ ಏನನ್ನು ನೋಡಬೇಕೆಂದು ಶಿಫಾರಸು ಕೇಳುತ್ತಾನೆ.

1.  ಸಂಕ್ಷಿಪ್ತ ಉತ್ತರಗಳಿಗಾಗಿ ವಿನ್ಯಾಸಗೊಳಿಸಲಾದ `FrontDesk` ಏಜೆಂಟ್, ಲೂವ್ರ್ ಮ್ಯೂಸಿಯಂಗೆ ಭೇಟಿ ನೀಡುವಂತೆ ಶಿಫಾರಸು ಮಾಡುತ್ತದೆ.
2.  ನೈಜ ಅನುಭವಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡುವ `Concierge` ಏಜೆಂಟ್ ಈ ಶಿಫಾರಸನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. ಅದು ಅದನ್ನು ಪರಿಶೀಲಿಸಿ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡುತ್ತದೆ ಮತ್ತು ಸ್ಥಳೀಯರಿಗೆ ಹೆಚ್ಚು ಹತ್ತಿರವಾದ, ಪ್ರವಾಸಿಗರ ದಟ್ಟಣೆ ಕಡಿಮೆ ಇರುವ ಪರ್ಯಾಯವನ್ನು ಸೂಚಿಸುತ್ತದೆ.

#### Python ಅಳವಡಿಕೆಯ ವಿಶ್ಲೇಷಣೆ

Python ಉದಾಹರಣೆಯಲ್ಲಿ, ಮೊದಲು ಎರಡು ಏಜೆಂಟ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ ರಚಿಸುತ್ತೇವೆ; ಪ್ರತಿಯೊಂದಕ್ಕೂ ನಿರ್ದಿಷ್ಟ ಸೂಚನೆಗಳನ್ನು ನೀಡಲಾಗುತ್ತದೆ.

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

ನಂತರ, ಗ್ರಾಫ್ ನಿರ್ಮಿಸಲು `WorkflowBuilder` ಅನ್ನು ಬಳಸಲಾಗುತ್ತದೆ. `front_desk_agent` ಅನ್ನು ಆರಂಭಿಕ ಬಿಂದುವಾಗಿ ಹೊಂದಿಸಿ, ಅದರ ಔಟ್‌ಪುಟ್ ಅನ್ನು `reviewer_agent` ಗೆ ಸಂಪರ್ಕಿಸಲು ಎಡ್ಜ್ ರಚಿಸಲಾಗುತ್ತದೆ.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

ಕೊನೆಯದಾಗಿ, ಆರಂಭಿಕ ಬಳಕೆದಾರ ಪ್ರಾಂಪ್ಟ್‌ನೊಂದಿಗೆ ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗುತ್ತದೆ.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) ಅಳವಡಿಕೆಯ ವಿಶ್ಲೇಷಣೆ

.NET ಅಳವಡಿಕೆಯ ತರ್ಕವೂ ಬಹುತೇಕ ಇದೇ ರೀತಿಯಾಗಿದೆ. ಮೊದಲು, ಏಜೆಂಟ್‌ಗಳ ಹೆಸರುಗಳು ಮತ್ತು ಸೂಚನೆಗಳಿಗಾಗಿ ಸ್ಥಿರಾಂಕಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲಾಗುತ್ತದೆ.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET ಏಜೆಂಟ್‌ಗಳು Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನಿಂದ ಪಡೆದ, ಮಾದರಿ-ಆಧಾರಿತ Responses ಕ್ಲೈಂಟ್ ಅನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ. `WorkflowBuilder` ಮುಂಭಾಗದ ಮೇಜಿನ ಶಿಫಾರಸನ್ನು ಪರಿಶೀಲಕರಿಗೆ ಕಳುಹಿಸುತ್ತದೆ.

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

ನಂತರ, ಬಳಕೆದಾರರ ಸಂದೇಶದೊಂದಿಗೆ ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ಚಲಾಯಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಫಲಿತಾಂಶಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಆಗಿ ಹಿಂದಿರುಗಿಸಲಾಗುತ್ತದೆ.

### ಪ್ರಕರಣ 2: ಬಹು-ಹಂತದ ಕ್ರಮಾನುಗತ ವರ್ಕ್‌ಫ್ಲೋ

ಈ ಮಾದರಿಯು ಮೂಲಭೂತ ಕ್ರಮಕ್ಕೆ ಇನ್ನಷ್ಟು ಏಜೆಂಟ್‌ಗಳನ್ನು ಸೇರಿಸುತ್ತದೆ. ಹಲವು ಹಂತಗಳ ಪರಿಷ್ಕರಣೆ ಅಥವಾ ರೂಪಾಂತರ ಅಗತ್ಯವಿರುವ ಪ್ರಕ್ರಿಯೆಗಳಿಗೆ ಇದು ಸೂಕ್ತವಾಗಿದೆ.

#### ಸನ್ನಿವೇಶದ ಹಿನ್ನೆಲೆ

ಬಳಕೆದಾರನು ವಾಸದ ಕೋಣೆಯ ಚಿತ್ರವನ್ನು ನೀಡಿ, ಪೀಠೋಪಕರಣಗಳ ಬೆಲೆಪಟ್ಟಿಯನ್ನು ಕೇಳುತ್ತಾನೆ.

1.  **ಮಾರಾಟ ಏಜೆಂಟ್**: ಚಿತ್ರದಲ್ಲಿರುವ ಪೀಠೋಪಕರಣಗಳನ್ನು ಗುರುತಿಸಿ ಪಟ್ಟಿಯನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತದೆ.
2.  **ಬೆಲೆ ಏಜೆಂಟ್**: ವಸ್ತುಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆದು, ಬಜೆಟ್, ಮಧ್ಯಮ ಮತ್ತು ಪ್ರೀಮಿಯಂ ಆಯ್ಕೆಗಳನ್ನು ಒಳಗೊಂಡ ವಿವರವಾದ ಬೆಲೆ ವಿಭಜನೆಯನ್ನು ನೀಡುತ್ತದೆ.
3.  **ಉಲ್ಲೇಖಪಟ್ಟಿ ಏಜೆಂಟ್**: ಬೆಲೆಗಳನ್ನು ಸೇರಿಸಿರುವ ಪಟ್ಟಿಯನ್ನು ಪಡೆದು, ಅದನ್ನು Markdown ನಲ್ಲಿ ಔಪಚಾರಿಕ ಬೆಲೆಪಟ್ಟಿ ದಾಖಲೆಯಾಗಿ ರೂಪಿಸುತ್ತದೆ.

*Sales -\> Price -\> Quote ವರ್ಕ್‌ಫ್ಲೋದ ರೇಖಾಚಿತ್ರ.*

#### Python ಅಳವಡಿಕೆಯ ವಿಶ್ಲೇಷಣೆ

ವಿಶೇಷ ಪಾತ್ರವಿರುವ ಮೂರು ಏಜೆಂಟ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲಾಗಿದೆ. ಸರಪಳಿಯನ್ನು ರಚಿಸಲು `add_edge` ಬಳಸಿ ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ನಿರ್ಮಿಸಲಾಗುತ್ತದೆ: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

ಇನ್‌ಪುಟ್ ಒಂದು `ChatMessage` ಆಗಿದ್ದು, ಅದರಲ್ಲಿ ಪಠ್ಯ ಮತ್ತು ಚಿತ್ರದ URI ಎರಡೂ ಇರುತ್ತವೆ. ಅಂತಿಮ ಬೆಲೆಪಟ್ಟಿ ರಚನೆಯಾಗುವವರೆಗೆ, ಪ್ರತಿ ಏಜೆಂಟ್‌ನ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಮುಂದಿನದಕ್ಕೆ ಕ್ರಮವಾಗಿ ಕಳುಹಿಸುವ ಕೆಲಸವನ್ನು ಫ್ರೇಮ್‌ವರ್ಕ್ ನಿರ್ವಹಿಸುತ್ತದೆ.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) ಅಳವಡಿಕೆಯ ವಿಶ್ಲೇಷಣೆ

.NET ಉದಾಹರಣೆಯು Python ಆವೃತ್ತಿಯನ್ನೇ ಹೋಲುತ್ತದೆ. ಮೂರು ಏಜೆಂಟ್‌ಗಳನ್ನು (`salesAgent`, `priceAgent`, `quoteAgent`) ರಚಿಸಲಾಗುತ್ತದೆ. `WorkflowBuilder` ಅವುಗಳನ್ನು ಕ್ರಮವಾಗಿ ಸಂಪರ್ಕಿಸುತ್ತದೆ.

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

ಚಿತ್ರದ ಡೇಟಾವನ್ನು (ಬೈಟ್‌ಗಳಾಗಿ) ಮತ್ತು ಪಠ್ಯ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಒಳಗೊಂಡಂತೆ ಬಳಕೆದಾರರ ಸಂದೇಶವನ್ನು ರಚಿಸಲಾಗುತ್ತದೆ. `InProcessExecution.RunStreamingAsync` ವಿಧಾನವು ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ ಮತ್ತು ಸ್ಟ್ರೀಮ್‌ನಿಂದ ಅಂತಿಮ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಪಡೆಯಲಾಗುತ್ತದೆ.

### ಪ್ರಕರಣ 3: ಏಕಕಾಲೀನ ವರ್ಕ್‌ಫ್ಲೋ

ಸಮಯ ಉಳಿಸಲು ಕಾರ್ಯಗಳನ್ನು ಏಕಕಾಲದಲ್ಲಿ ಮಾಡಬಹುದಾದಾಗ ಈ ಮಾದರಿಯನ್ನು ಬಳಸಲಾಗುತ್ತದೆ. ಇದರಲ್ಲಿ ಹಲವು ಏಜೆಂಟ್‌ಗಳಿಗೆ "fan-out" ಮಾಡುವುದು ಮತ್ತು ಫಲಿತಾಂಶಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸಲು "fan-in" ಮಾಡುವುದು ಸೇರಿದೆ.

#### ಸನ್ನಿವೇಶದ ಹಿನ್ನೆಲೆ

ಬಳಕೆದಾರನು ಸಿಯಾಟಲ್ ಪ್ರವಾಸವನ್ನು ಯೋಜಿಸಲು ಕೇಳುತ್ತಾನೆ.

1.  **ವಿತರಕ (Fan-Out)**: ಬಳಕೆದಾರರ ವಿನಂತಿಯನ್ನು ಒಂದೇ ಸಮಯದಲ್ಲಿ ಎರಡು ಏಜೆಂಟ್‌ಗಳಿಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ.
2.  **ಸಂಶೋಧಕ ಏಜೆಂಟ್**: ಡಿಸೆಂಬರ್‌ನಲ್ಲಿ ಸಿಯಾಟಲ್ ಪ್ರವಾಸಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಆಕರ್ಷಣೆಗಳು, ಹವಾಮಾನ ಮತ್ತು ಪ್ರಮುಖ ಪರಿಗಣನೆಗಳನ್ನು ಸಂಶೋಧಿಸುತ್ತದೆ.
3.  **ಯೋಜಕ ಏಜೆಂಟ್**: ದಿನದಿಂದ ದಿನಕ್ಕೆ ವಿವರವಾದ ಪ್ರಯಾಣದ ವೇಳಾಪಟ್ಟಿಯನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ಸಿದ್ಧಪಡಿಸುತ್ತದೆ.
4.  **ಒಟ್ಟುಗೂಡಿಸುವಿಕೆ (Fan-In)**: ಸಂಶೋಧಕ ಮತ್ತು ಯೋಜಕ ಇಬ್ಬರ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಸಂಗ್ರಹಿಸಿ ಅಂತಿಮ ಫಲಿತಾಂಶವಾಗಿ ಒಟ್ಟಿಗೆ ನೀಡಲಾಗುತ್ತದೆ.

*ಸಂಶೋಧಕ ಮತ್ತು ಯೋಜಕರ ಏಕಕಾಲೀನ ವರ್ಕ್‌ಫ್ಲೋದ ರೇಖಾಚಿತ್ರ.*

#### Python ಅಳವಡಿಕೆಯ ವಿಶ್ಲೇಷಣೆ

ಎರಡೂ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಒಂದೇ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸಲು ನೋಟ್‌ಬುಕ್ `InputDispatcher` ಎಕ್ಸಿಕ್ಯೂಟರ್ ಅನ್ನು ಬಳಸುತ್ತದೆ. `WorkflowBuilder` ಆ ಸಂದೇಶವನ್ನು ಎರಡೂ ಕಡೆಗೆ ಕಳುಹಿಸಿ, ಎರಡೂ ಏಜೆಂಟ್‌ಗಳನ್ನು ಔಟ್‌ಪುಟ್ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳಾಗಿ ನಿಗದಿಪಡಿಸುತ್ತದೆ:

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

ಎರಡೂ ಏಜೆಂಟ್‌ಗಳು ಮೂಲ ವಿನಂತಿಯನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ಸ್ವೀಕರಿಸುತ್ತವೆ. ಯೋಜಕ ಆ ವಿನಂತಿಯಿಂದ ಪ್ರಯಾಣದ ವೇಳಾಪಟ್ಟಿಯನ್ನು ರಚಿಸುತ್ತದೆ; ಈ ಗ್ರಾಫ್‌ನಲ್ಲಿ ಅದು ಸಂಶೋಧಕನ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಬಳಸಲಾಗುವುದಿಲ್ಲ. ಪ್ರತಿ ಉತ್ತರಕ್ಕೆ ಅದರ `event.executor_id` ಅನ್ನು ಗುರುತಿಸಲು ವರ್ಕ್‌ಫ್ಲೋದ ಔಟ್‌ಪುಟ್ ಘಟನೆಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡಿ; ಪೂರ್ಣಗೊಳ್ಳುವ ಕ್ರಮ ಬದಲಾಗಬಹುದು, ಆದ್ದರಿಂದ ಪ್ರತಿಕ್ರಿಯೆಯ ಸ್ಥಾನವನ್ನು ಆಧರಿಸಿ ಅರ್ಥ ನಿರ್ಧರಿಸಬೇಡಿ.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

ಯೋಜಕನು ಸಂಶೋಧಕನ ಕಂಡುಕೊಂಡ ಮಾಹಿತಿಯನ್ನು ಬಳಸಬೇಕಾದರೆ, fan-out ಬದಲಿಗೆ ಕ್ರಮಾನುಗತ ಎಡ್ಜ್ ಬಳಸಿ:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ಕ್ರಮಾನುಗತ ಗ್ರಾಫ್‌ನಲ್ಲಿ, ಯೋಜಕ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಮೊದಲು ಸಂಶೋಧಕನ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಯೋಜಕನಿಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ. ಈ ಮಾದರಿಗಾಗಿ [ಕ್ರಮಾನುಗತ ವರ್ಕ್‌ಫ್ಲೋ ಉದಾಹರಣೆ](#case-2-multi-step-sequential-workflow) ನೋಡಿ.

#### .NET (C\#) ಅಳವಡಿಕೆಯ ವಿಶ್ಲೇಷಣೆ

.NET ನಲ್ಲಿ, ಈ ಮಾದರಿಯನ್ನು ಹೆಚ್ಚು ಸ್ಪಷ್ಟವಾಗಿ ವ್ಯಾಖ್ಯಾನಿಸಬೇಕಾಗುತ್ತದೆ. fan-out ಮತ್ತು fan-in ತರ್ಕವನ್ನು ನಿರ್ವಹಿಸಲು ಕಸ್ಟಮ್ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳನ್ನು (`ConcurrentStartExecutor` ಮತ್ತು `ConcurrentAggregationExecutor`) ರಚಿಸಲಾಗುತ್ತದೆ.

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

ನಂತರ, `WorkflowBuilder` ಈ ಕಸ್ಟಮ್ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು ಮತ್ತು ಏಜೆಂಟ್‌ಗಳನ್ನು ಒಳಗೊಂಡ ಗ್ರಾಫ್ ನಿರ್ಮಿಸಲು `AddFanOutEdge` ಮತ್ತು `AddFanInBarrierEdge` ಅನ್ನು ಬಳಸುತ್ತದೆ.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ಪ್ರಕರಣ 4: ಷರತ್ತುಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋ

ಷರತ್ತುಬದ್ಧ ವರ್ಕ್‌ಫ್ಲೋಗಳು ಕವಲೊಡೆಯುವ ತರ್ಕವನ್ನು ಪರಿಚಯಿಸುತ್ತವೆ; ಮಧ್ಯಂತರ ಫಲಿತಾಂಶಗಳ ಆಧಾರದ ಮೇಲೆ ವ್ಯವಸ್ಥೆಯು ವಿಭಿನ್ನ ಮಾರ್ಗಗಳನ್ನು ಅನುಸರಿಸಲು ಇದರಿಂದ ಸಾಧ್ಯವಾಗುತ್ತದೆ.

#### ಸನ್ನಿವೇಶದ ಹಿನ್ನೆಲೆ

ಈ ವರ್ಕ್‌ಫ್ಲೋ ತಾಂತ್ರಿಕ ಟ್ಯುಟೋರಿಯಲ್ ರಚನೆ ಮತ್ತು ಪ್ರಕಟಣೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸುತ್ತದೆ.

1.  **ಪ್ರಚಾರಕ ಏಜೆಂಟ್**: ನೀಡಲಾದ ರೂಪರೇಖೆ ಮತ್ತು URL ಗಳ ಆಧಾರದ ಮೇಲೆ ಟ್ಯುಟೋರಿಯಲ್‌ನ ಕರಡನ್ನು ಬರೆಯುತ್ತದೆ.
2.  **ವಿಷಯ ಪರಿಶೀಲಕ ಏಜೆಂಟ್**: ಕರಡನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಪದಗಳ ಸಂಖ್ಯೆ 200 ಪದಗಳಿಗಿಂತ ಹೆಚ್ಚಿದೆಯೇ ಎಂದು ನೋಡುತ್ತದೆ.
3.  **ಷರತ್ತುಬದ್ಧ ಕವಲು**:
      * **ಅನುಮೋದಿಸಿದರೆ (`Yes`)**: ವರ್ಕ್‌ಫ್ಲೋ `Publisher-Agent` ಗೆ ಮುಂದುವರಿಯುತ್ತದೆ.
      * **ತಿರಸ್ಕರಿಸಿದರೆ (`No`)**: ವರ್ಕ್‌ಫ್ಲೋ ನಿಲ್ಲುತ್ತದೆ ಮತ್ತು ತಿರಸ್ಕಾರದ ಕಾರಣವನ್ನು ಔಟ್‌ಪುಟ್ ಮಾಡುತ್ತದೆ.
4.  **ಪ್ರಕಾಶಕ ಏಜೆಂಟ್**: ಕರಡು ಅನುಮೋದನೆಯಾದರೆ, ಈ ಏಜೆಂಟ್ ವಿಷಯವನ್ನು Markdown ಫೈಲ್‌ಗೆ ಉಳಿಸುತ್ತದೆ.

#### Python ಅಳವಡಿಕೆಯ ವಿಶ್ಲೇಷಣೆ

ಷರತ್ತುಬದ್ಧ ತರ್ಕವನ್ನು ಅಳವಡಿಸಲು ಈ ಉದಾಹರಣೆಯು `select_targets` ಎಂಬ ಕಸ್ಟಮ್ ಫಂಕ್ಷನ್ ಅನ್ನು ಬಳಸುತ್ತದೆ. ಈ ಫಂಕ್ಷನ್ ಅನ್ನು `add_multi_selection_edge_group` ಗೆ ನೀಡಲಾಗುತ್ತದೆ ಮತ್ತು ಪರಿಶೀಲಕರ ಔಟ್‌ಪುಟ್‌ನ `review_result` ಫೀಲ್ಡ್ ಆಧರಿಸಿ ವರ್ಕ್‌ಫ್ಲೋವನ್ನು ನಿರ್ದೇಶಿಸುತ್ತದೆ.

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
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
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

ಏಜೆಂಟ್‌ಗಳಿಂದ ಬಂದ JSON ಔಟ್‌ಪುಟ್ ಅನ್ನು ಪಾರ್ಸ್ ಮಾಡಿ, ಆಯ್ಕೆ ಫಂಕ್ಷನ್ ಪರಿಶೀಲಿಸಬಹುದಾದ ಬಲವಾದ ಟೈಪ್ ಹೊಂದಿದ ಆಬ್ಜೆಕ್ಟ್‌ಗಳಾಗಿ ಪರಿವರ್ತಿಸಲು `to_reviewer_result` ನಂತಹ ಕಸ್ಟಮ್ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳನ್ನು ಬಳಸಲಾಗುತ್ತದೆ.

#### .NET (C\#) ಅಳವಡಿಕೆಯ ವಿಶ್ಲೇಷಣೆ

.NET ನಲ್ಲಿ, ಕರಡು ಬರಹಗಾರ ಪ್ರಾಜೆಕ್ಟ್‌ನ Grounding with Bing Search ಸಂಪರ್ಕವನ್ನು ಬಳಸುತ್ತಾನೆ. ಪರಿಶೀಲಕರ ರಚನಾತ್ಮಕ ಪ್ರತಿಕ್ರಿಯೆಯು `ReviewResult` ಆಗುತ್ತದೆ; ಟೈಪ್ ಹೊಂದಿದ ಎಡ್ಜ್ ಷರತ್ತುಗಳು Code Interpreter ಪ್ರಕಾಶಕ ಅಥವಾ ಪರಿಷ್ಕರಣೆ ಸೂಚನೆಯನ್ನು ಆಯ್ಕೆ ಮಾಡುತ್ತವೆ.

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

`Yes` ಮಾತ್ರ `publishExecutor` ಅನ್ನು ತಲುಪುತ್ತದೆ; `No` ಪರಿಷ್ಕರಣೆಗಾಗಿ ಕಾರಣ ಮತ್ತು ಕರಡನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತದೆ. ಪರಿಶೀಲನಾ ಎಕ್ಸಿಕ್ಯೂಟರ್ ಬೇರೆ ಯಾವುದೇ ಮೌಲ್ಯವನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.

## ಸಮಾರೋಪ

Microsoft Agent Framework Workflow ಸಂಕೀರ್ಣ ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ಸಂಯೋಜಿಸಲು ದೃಢವಾದ ಮತ್ತು ಹೊಂದಿಕೊಳ್ಳುವ ಅಡಿಪಾಯ ಒದಗಿಸುತ್ತದೆ. ಇದರ ಗ್ರಾಫ್ ಆಧಾರಿತ ವಾಸ್ತುಶಿಲ್ಪ ಮತ್ತು ಪ್ರಮುಖ ಘಟಕಗಳನ್ನು ಬಳಸಿಕೊಂಡು, ಡೆವಲಪರ್‌ಗಳು Python ಮತ್ತು .NET ಎರಡರಲ್ಲಿಯೂ ಸುಧಾರಿತ ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸಿ ಅಳವಡಿಸಬಹುದು. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸರಳ ಕ್ರಮಾನುಗತ ಸಂಸ್ಕರಣೆ, ಸಮಾನಾಂತರ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಅಥವಾ ಕ್ರಿಯಾತ್ಮಕ ಷರತ್ತುಬದ್ಧ ತರ್ಕದ ಅಗತ್ಯವಿರಲಿ, ಶಕ್ತಿಶಾಲಿ, ವಿಸ್ತರಿಸಬಹುದಾದ ಮತ್ತು ಟೈಪ್-ಸುರಕ್ಷಿತ AI ಆಧಾರಿತ ಪರಿಹಾರಗಳನ್ನು ನಿರ್ಮಿಸಲು ಬೇಕಾದ ಸಾಧನಗಳನ್ನು ಈ ಫ್ರೇಮ್‌ವರ್ಕ್ ಒದಗಿಸುತ್ತದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->