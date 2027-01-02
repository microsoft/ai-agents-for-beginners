# Microsoft Foundry でエージェントを作成する

この演習では、Microsoft Foundry プロジェクトでプロンプトエージェントを作成し、架空のフライト情報を使ってテストします。Foundry はモデル、指示、ツールのバージョンを保存し、エージェントを呼び出すとプロンプトエージェントのループを実行します。この演習は実在する航空会社に接続したり、フライトを予約したりするものではありません。

## 前提条件

- Azure サブスクリプションと、デプロイ済みのチャットモデルがある Microsoft Foundry プロジェクト。
- プロジェクトで **Foundry User** ロールが必要です。次の手順に従って [コースのセットアップ](../00-course-setup/README.md) に進み、サインインしてアクセス権を確認してください。
- プロジェクトのリージョンで使用できるモデルのデプロイ。モデルの呼び出しには料金が発生する場合があります。

## プロンプトエージェントを作成する

1. を開き、 [Microsoft Foundry](https://ai.azure.com) を選択して、プロジェクトを選びます。
2. プロジェクトのホームページで、 <strong>エージェントを構築</strong>, の下にある <strong>エージェントを作成</strong>.
3. を選択します。 `flight-assistant-demo`.
4. 「エージェントの作成」ページで、
5. 一意のエージェント名を入力します。例:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. デプロイ済みのモデルを選択します。 **次のような指示を追加します。** を選択してエージェントのプレイグラウンドを開きます。指示が表示されたら、エージェントの定義を確認して保存します。

## 複数ターンの会話をテストする

1. 次のように質問します: `What time does Northstar 204 depart?`
2. 続けて質問します: `Which cities does it connect?`
3. エージェントが架空の指示に基づいて回答し、同じ会話内での追加質問を理解することを確認します。

このエージェントはリアルタイムのフライト情報を持ちません。回答は、指示に基づくプロンプトエージェントの動作を示すものであり、旅行情報ではありません。

## Microsoft Copilot ハーネスのプレビューを試す

Microsoft Copilot ハーネスは、次のためのオプションのランタイムです。 <strong>新しいプロンプトエージェント</strong>, これは別種のエージェントではありません。ポータルで試すには、別のプロンプトエージェントを作成し、 **Microsoft Copilot ハーネスを使用** を作成時に選択します。現在のプレビューでは、既存のエージェントをこのランタイムに切り替えることはできません。

プロジェクトはサポート対象のリージョンにあり、推論とツール呼び出しに対応するモデルを使用している必要があります。プレビューでは、サービスと組織のポリシーに従い、分離されたワークスペースツールが既定で有効になります。架空のデータを使ってテストし、 [Copilot ハーネスのガイド](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)でプレビューの制限事項を確認してください。また、このプレビューを本番ワークロードに使用しないでください。

SDK を使う方法については、実行可能な [プロンプトエージェントのハーネスのサンプル](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)を参照してください。このサンプルでは、一意の名前を持つエージェントを作成し、エージェント専用の Responses エンドポイントを介して呼び出した後、会話とエージェントを削除します。

## 独自のコードが必要な場合は、ホステッドエージェントを選ぶ

ホステッドエージェントは、別のデプロイ方法です。アプリケーションのコードとフレームワークを用意すると、Foundry がその結果のサービスを実行します。デプロイには、追加のプロジェクト権限とサービスのセットアップが必要です。プロンプトエージェントの定義やローカルの `ResponsesHostServer` だけでは、コードはデプロイされません。

最新の [ホステッドエージェントのクイックスタート](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) と、その [Microsoft Agent Framework Responses のサンプル](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)に従ってください。プロジェクトの権限、モデルとトレースの前提条件、デプロイ、呼び出し、クリーンアップについて説明しています。ローカルのフレームワークエージェントとデプロイ済みエージェントの違いについては、 [レッスン 16](../16-deploying-scalable-agents/README.md).

## を参照してください。

不要になった場合は、自分で作成したデモエージェントだけを削除してください。他のレッスンや学習者が使用している場合は、共有プロジェクトとモデルのデプロイを残してください。SDK ハーネスのサンプルでは、作成したバージョンと会話が自動的に削除されます。

## 関連資料

- [プロンプトエージェントを作成する](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry のプロンプトエージェント](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [プロンプトエージェントで Microsoft Copilot ハーネスを使用する (プレビュー)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [ホステッドエージェントをデプロイする](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry のロールベースのアクセス制御](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->