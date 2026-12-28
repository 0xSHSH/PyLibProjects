importScripts("./runtime/pyodide.js");
const ready = loadPyodide({
  indexURL: new URL("./runtime/", self.location).href,
});
ready
  .then(() => postMessage({ ready: true }))
  .catch((e) => postMessage({ fatal: String(e) }));
onmessage = async ({ data: { code, input } }) => {
  try {
    const py = await ready;
    py.globals.set("_source", code);
    py.globals.set("_text", input);
    const output = py.runPython(`
import io, contextlib, sys, traceback
def _execute(source,text):
    class Limit(io.StringIO):
        def write(self,s):
            if self.tell()+len(s)>32000:
                raise ValueError("Output limit reached")
            return super().write(s)
    stream=Limit()
    prev=sys.stdin
    try:
        sys.stdin=io.StringIO(text+"\\n")
        with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
            exec(compile(source,"project.py","exec"),{"__name__":"__main__"})
        return stream.getvalue().strip()
    finally:
        sys.stdin=prev
_execute(_source,_text)
`);
    postMessage({ output });
  } catch (e) {
    postMessage({
      error: String(e).split('File "project.py"').pop().slice(-1500),
    });
  }
};
