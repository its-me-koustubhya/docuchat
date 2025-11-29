function MessageBubble({ message, isUser }) {
  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"} mb-4`}>
      <div
        className={`max-w-[70%] rounded-2xl px-4 py-3 ${
          isUser ? "bg-blue-600 text-white" : "bg-gray-100 text-gray-800"
        }`}
      >
        {/* Message text */}
        <p className="whitespace-pre-wrap">{message.text}</p>

        {/* Sources (only for AI messages) */}
        {!isUser && message.sources && message.sources.length > 0 && (
          <div className="mt-3 pt-3 border-t border-gray-300">
            <p className="text-xs font-semibold mb-2 text-gray-600">
              Sources ({message.sources.length}):
            </p>
            {message.sources.map((source, idx) => (
              <div
                key={idx}
                className="text-xs bg-white rounded p-2 mb-1 text-gray-700"
              >
                <p className="font-semibold">
                  📄 {source.filename} (Chunk {source.chunk_index})
                </p>
                <p className="mt-1 text-gray-600">{source.text}</p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default MessageBubble;
