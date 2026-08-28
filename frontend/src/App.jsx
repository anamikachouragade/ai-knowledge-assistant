import { useEffect, useState } from "react";
import "./App.css";


const API_URL = "http://127.0.0.1:8000";


function App() {

  const [file, setFile] = useState(null);
  const [uploadStatus, setUploadStatus] = useState("");

  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);

  const [documents, setDocuments] = useState([]);
  const [conversations, setConversations] = useState([]);

  const [loadingUpload, setLoadingUpload] = useState(false);
  const [loadingAnswer, setLoadingAnswer] = useState(false);


  const loadDocuments = async () => {

    try {

      const response = await fetch(
        `${API_URL}/documents`
      );

      const data = await response.json();

      setDocuments(data);

    } catch (error) {

      console.error(
        "Failed to load documents:",
        error
      );

    }
  };


  const loadConversations = async () => {

    try {

      const response = await fetch(
        `${API_URL}/conversations`
      );

      const data = await response.json();

      setConversations(data);

    } catch (error) {

      console.error(
        "Failed to load conversations:",
        error
      );

    }
  };


  useEffect(() => {

    loadDocuments();
    loadConversations();

  }, []);


  const handleUpload = async () => {

    if (!file) {

      setUploadStatus(
        "Please select a PDF first."
      );

      return;
    }

    setLoadingUpload(true);
    setUploadStatus("");

    const formData = new FormData();

    formData.append("file", file);

    try {

      const response = await fetch(
        `${API_URL}/documents/upload`,
        {
          method: "POST",
          body: formData
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Upload failed."
        );
      }

      setUploadStatus(
        `Uploaded successfully: ${data.filename}`
      );

      setFile(null);

      await loadDocuments();

    } catch (error) {

      setUploadStatus(
        `Upload failed: ${error.message}`
      );

    } finally {

      setLoadingUpload(false);

    }
  };


  const handleAsk = async () => {

    if (!question.trim()) {
      return;
    }

    setLoadingAnswer(true);
    setAnswer("");
    setSources([]);

    try {

      const response = await fetch(
        `${API_URL}/ask`,
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json"
          },

          body: JSON.stringify({
            question: question
          })
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Question failed."
        );
      }

      setAnswer(data.answer);
      setSources(data.sources || []);

      await loadConversations();

    } catch (error) {

      setAnswer(
        `Error: ${error.message}`
      );

    } finally {

      setLoadingAnswer(false);

    }
  };


  return (

    <div className="app">

      <header className="header">

        <h1>AI Knowledge Assistant</h1>

        <p>
          RAG-based document question answering
        </p>

      </header>


      <main className="container">

        {/* Upload */}

        <section className="card">

          <h2>Upload Document</h2>

          <p className="description">
            Upload a PDF to add it to your knowledge base.
          </p>

          <div className="upload-row">

            <input
              type="file"
              accept=".pdf"
              onChange={(event) =>
                setFile(event.target.files[0])
              }
            />

            <button
              onClick={handleUpload}
              disabled={loadingUpload}
            >
              {loadingUpload
                ? "Processing..."
                : "Upload PDF"}
            </button>

          </div>

          {uploadStatus && (

            <p className="status">
              {uploadStatus}
            </p>

          )}

        </section>


        {/* Documents */}

        <section className="card">

          <h2>Documents</h2>

          {documents.length === 0 ? (

            <p className="description">
              No documents uploaded yet.
            </p>

          ) : (

            <div>

              {documents.map((document) => (

                <div
                  className="document"
                  key={document.id}
                >

                  <span>
                    📄 {document.filename}
                  </span>

                  <span>
                    {new Date(
                      document.uploaded_at
                    ).toLocaleString()}
                  </span>

                </div>

              ))}

            </div>

          )}

        </section>


        {/* Question */}

        <section className="card">

          <h2>Ask a Question</h2>

          <textarea
            value={question}
            onChange={(event) =>
              setQuestion(event.target.value)
            }
            placeholder="What is the main objective of this document?"
            rows="4"
          />

          <button
            className="ask-button"
            onClick={handleAsk}
            disabled={loadingAnswer}
          >
            {loadingAnswer
              ? "Thinking..."
              : "Ask Question"}
          </button>

        </section>


        {/* Answer */}

        {answer && (

          <section className="card">

            <h2>Answer</h2>

            <div className="answer">
              {answer}
            </div>

          </section>

        )}


        {/* Sources */}

        {sources.length > 0 && (

          <section className="card">

            <h2>Sources</h2>

            {sources.map((source, index) => (

              <div
                className="source"
                key={index}
              >

                <strong>
                  [{index + 1}] {source.filename}
                </strong>

                <span>
                  Page {source.page_number}
                </span>

              </div>

            ))}

          </section>

        )}


        {/* History */}

        <section className="card">

          <h2>Conversation History</h2>

          {conversations.length === 0 ? (

            <p className="description">
              No conversations yet.
            </p>

          ) : (

            conversations.map((conversation) => (

              <div
                className="conversation"
                key={conversation.id}
              >

                <div className="question-history">

                  <strong>
                    Q:
                  </strong>

                  <span>
                    {conversation.question}
                  </span>

                </div>

                <div className="answer-history">

                  <strong>
                    A:
                  </strong>

                  <span>
                    {conversation.answer}
                  </span>

                </div>

              </div>

            ))

          )}

        </section>

      </main>

    </div>
  );
}


export default App;