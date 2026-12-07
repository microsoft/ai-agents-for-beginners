# Microsoft Foundry でエージェントを作成する

この演習では、Microsoft Foundry プロジェクトでプロンプト エージェントを作成し、架空のフライト情報を使ってテストします。Foundry はモデル、指示、ツールのバージョンを保存し、エージェントを呼び出すとプロンプト エージェントのループを実行します。この演習は実際の航空会社に接続したり、フライトを予約したりするものではありません。

## 前提条件

- Azure サブスクリプションと、チャット モデルがデプロイされた Microsoft Foundry プロジェクト。
- プロジェクトの **Foundry User** ロール。[コースのセットアップ](../00-course-setup/README.md)に従ってサインインし、アクセスを確認します。
- プロジェクトのリージョンで利用できるモデルのデプロイ。モデルの呼び出しには料金が発生する場合があります。

## プロンプト エージェントを作成する

1. [Microsoft Foundry](https://ai.azure.com) を開き、プロジェクトを選択します。
2. プロジェクトのホーム ページで、<strong>エージェントを構築する</strong> の下にある <strong>エージェントを作成する</strong> を選択します。
3. `flight-assistant-demo` のような一意のエージェント名を入力します。
4. デプロイ済みのモデルを選択します。
5. 次のような指示を追加します。

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. <strong>作成</strong> を選択して、エージェントのプレイグラウンドを開きます。プロンプトが表示された場合は、エージェント定義を確認して保存します。

## 複数ターンの会話をテストする

1. 次のように質問します。`What time does Northstar 204 depart?`
2. 続けて質問します。`Which cities does it connect?`
3. エージェントが架空の指示に基づいて回答し、同じ会話内の追加質問を理解していることを確認します。

このエージェントはリアルタイムのフライト データを持っていません。その回答は、指示に基づくプロンプト エージェントの動作を示すものであり、旅行情報ではありません。

## Microsoft Copilot ハーネスのプレビューを試す

Microsoft Copilot ハーネスは、<strong>新しいプロンプト エージェント</strong>用のオプションのランタイムであり、別のエージェントの種類ではありません。ポータルで試すには、別のプロンプト エージェントを作成し、作成中に **Microsoft Copilot ハーネスを使用する** を選択します。現在のプレビューでは、既存のエージェントをこのランタイムに切り替えることはできません。

プロジェクトはサポートされているリージョンにあり、推論とツール呼び出しをサポートするモデルを備えている必要があります。プレビューでは、サービスおよび組織のポリシーに従い、分離されたワークスペース ツールが既定で有効になります。架空のデータを使ってテストし、[Copilot ハーネス ガイド](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)でプレビューの制限事項を確認してください。また、このプレビューを運用ワークロードに使用しないでください。

SDK を使用する場合は、実行可能な[プロンプト エージェント ハーネスのサンプル](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)を参照してください。このサンプルでは、一意の名前のエージェントを作成し、エージェント スコープの Responses エンドポイントを通じて呼び出し、会話とエージェントを削除します。

## 独自のコードが必要な場合はホステッド エージェントを選ぶ

ホステッド エージェントは別のデプロイ方法です。アプリケーション コードとフレームワークを用意すると、Foundry がその結果のサービスを実行します。デプロイには、追加のプロジェクト権限とサービスのセットアップが必要です。プロンプト エージェントの定義やローカルの `ResponsesHostServer` だけではコードはデプロイされません。

現行の[ホステッド エージェントのクイックスタート](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)と[Microsoft Agent Framework Responses のサンプル](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)に従ってください。プロジェクトの権限、モデルとトレースの前提条件、デプロイ、呼び出し、クリーンアップについて説明しています。ローカルのフレームワーク エージェントとデプロイ済みエージェントの違いについては、[レッスン 16](../16-deploying-scalable-agents/README.md)を参照してください。

## クリーンアップ

不要になった場合は、作成したデモ エージェントのみを削除してください。他のレッスンや学習者が共有プロジェクトとモデルのデプロイを使用している場合は、そのまま残してください。SDK ハーネスのサンプルでは、作成したバージョンと会話が自動的に削除されます。

## 参考資料

- [プロンプト エージェントを作成する](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry のプロンプト エージェント](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [プロンプト エージェントで Microsoft Copilot ハーネスを使用する (プレビュー)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [ホステッド エージェントをデプロイする](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry のロールベースのアクセス制御](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->