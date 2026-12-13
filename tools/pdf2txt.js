// macOS only: dump PDF text, one "=== PDF PAGE n ===" block per page.
// Usage: osascript -l JavaScript tools/pdf2txt.js /abs/in.pdf /abs/out.txt
ObjC.import('PDFKit'); ObjC.import('Foundation');
function run(argv){
  const doc=$.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(argv[0]));
  const n=doc.pageCount; let out=[];
  for(let i=0;i<n;i++){const s=doc.pageAtIndex(i).string; out.push('\n=== PDF PAGE '+(i+1)+' ===\n'+(s?ObjC.unwrap(s):''));}
  $.NSString.alloc.initWithUTF8String(out.join('')).writeToFileAtomicallyEncodingError($(argv[1]),true,4,null);
  return n+' pages';
}
