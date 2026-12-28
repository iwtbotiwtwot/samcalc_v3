package org.samresearchproject.samcalc;

import android.app.*;
import android.content.*;
import android.content.ClipboardManager;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.text.*;
import android.view.*;
import android.widget.*;
import com.chaquo.python.Python;
import java.util.concurrent.*;
import java.util.function.Consumer;

public class MainActivity extends Activity {
    final ExecutorService worker=Executors.newSingleThreadExecutor();
    final int ink=0xff112e43, teal=0xff00695e, mint=0xffd7eee9;
    LinearLayout page;
    EditText entry;
    TextView output;
    Button copy,precision;
    int digits=32, serial;
    ClipboardManager clipboard;
    int dp(int n){return Math.round(n*getResources().getDisplayMetrics().density);}
    GradientDrawable box(int color){
        GradientDrawable d=new GradientDrawable();
        d.setColor(color); d.setCornerRadius(dp(13)); return d;
    }
    TextView label(String s,int size){
        TextView t=new TextView(this); t.setText(s); t.setTextSize(size); t.setTextColor(ink);
        t.setPadding(dp(4),dp(12),dp(4),dp(8)); page.addView(t); return t;
    }
    LinearLayout row(){
        LinearLayout r=new LinearLayout(this); page.addView(r); return r;
    }
    Button button(LinearLayout r,String name,boolean primary,Runnable action){
        Button b=new Button(this); b.setText(name); b.setAllCaps(false);
        b.setTextSize(14); b.setBackground(box(primary?teal:mint));
        b.setTextColor(primary?0xffffffff:ink); b.setMinWidth(0);
        b.setPadding(dp(3),dp(5),dp(3),dp(5)); b.setMinimumHeight(dp(48));
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(0,-2,1);
        lp.setMargins(dp(3),dp(4),dp(3),dp(4)); r.addView(b,lp);
        b.setOnClickListener(v->action.run()); return b;
    }
    void reset(){
        serial++; copy.setEnabled(false); copy.setAlpha(.5f); output.setText("Your result will appear here.");
    }
    void call(String method,Consumer<String> done,Object... args){
        int id=++serial;
        worker.execute(()->{
            try{
                String s=Python.getInstance().getModule("mobile").callAttr(method,args).toString();
                runOnUiThread(()->{if(!isDestroyed()&&id==serial)done.accept(s);});
            }catch(RuntimeException e){
                runOnUiThread(()->{if(!isDestroyed()&&id==serial){reset();output.setText(e.getMessage());}});
            }
        });
    }
    void share(String text){
        clipboard.setPrimaryClip(ClipData.newPlainText("Duck",text));
        if(android.os.Build.VERSION.SDK_INT<33)Toast.makeText(this,"Copied. Paste into your AI chat.",Toast.LENGTH_SHORT).show();
    }
    void guide(String kind){call("guide",this::share,kind);}
    void chooseGame(){
        String[] levels=new String[28];
        for(int i=0;i<28;i++)levels[i]=(i+3)+" questions";
        new AlertDialog.Builder(this).setTitle("Guess my number")
            .setSingleChoiceItems(levels,5,(dialog,i)->{dialog.dismiss();startGame(i+3);})
            .setPositiveButton("Play 8",(d,i)->startGame(8)).setNegativeButton("Cancel",null).show();
    }
    void startGame(int limit){
        call("game_intro",s->new AlertDialog.Builder(this).setTitle("Guess my number")
            .setMessage(s).setPositiveButton("Ready",(d,i)->game(limit,""))
            .setNeutralButton("Change level",(d,i)->chooseGame())
            .setNegativeButton("Cancel",null).show(),limit);
    }
    void game(int limit,String answers){
        call("game_screen",s->{
            LinearLayout panel=new LinearLayout(this);
            panel.setOrientation(LinearLayout.VERTICAL);
            panel.setPadding(dp(16),dp(12),dp(16),dp(16));
            TextView prompt=new TextView(this);
            prompt.setText(s);prompt.setTextColor(ink);prompt.setTextSize(20);
            prompt.setPadding(dp(5),dp(4),dp(5),dp(20));panel.addView(prompt);
            LinearLayout choices=new LinearLayout(this);panel.addView(choices);
            LinearLayout controls=new LinearLayout(this);panel.addView(controls);
            ScrollView view=new ScrollView(this);view.addView(panel);
            AlertDialog dialog=new AlertDialog.Builder(this).setTitle("Guess my number").setView(view).create();
            if(s.startsWith("Your number")){
                button(choices,"Play again",true,()->{dialog.dismiss();startGame(limit);});
                button(choices,"Levels",false,()->{dialog.dismiss();chooseGame();});
            }else{
                for(String reply:new String[]{"Yes","No"}){
                    Button b=button(choices,reply,true,()->{dialog.dismiss();game(limit,answers+reply.charAt(0));});
                    b.setTextSize(22);b.setMinimumHeight(dp(68));
                }
            }
            if(!answers.isEmpty())button(controls,"Undo",false,()->{dialog.dismiss();game(limit,answers.substring(0,answers.length()-1));});
            button(controls,"Close",false,dialog::dismiss);
            dialog.setCanceledOnTouchOutside(false);dialog.show();
        },limit,answers);
    }
    void runCalc(){
        String command=entry.getText().toString().trim();
        if(command.matches("(?i)guess( +([3-9]|[12][0-9]|30))?")){
            startGame(command.length()==5?8:Integer.parseInt(command.substring(5).trim()));return;
        }
        reset(); output.setText("Calculating locally…");
        call("evaluate",s->{output.setText(s);copy.setEnabled(true);copy.setAlpha(1f);},entry.getText().toString(),digits);
    }
    void paste(){
        ClipData c=clipboard.getPrimaryClip();
        CharSequence t=c==null||c.getItemCount()==0?null:c.getItemAt(0).getText();
        if(t==null){Toast.makeText(this,"Copy commands as plain text first.",Toast.LENGTH_LONG).show();return;}
        reset();
        call("batch",s->new AlertDialog.Builder(this).setTitle("Review commands")
            .setMessage(s).setNegativeButton("Cancel",null)
            .setNeutralButton("Edit",(d,i)->entry.setText(s))
            .setPositiveButton("Run locally",(d,i)->{entry.setText(s);runCalc();}).show(),t.toString());
    }
    @Override public void onCreate(Bundle state){
        super.onCreate(state);
        clipboard=getSystemService(ClipboardManager.class);
        ScrollView scroll=new ScrollView(this); scroll.setBackgroundColor(0xfff3f8f7);
        scroll.setOnApplyWindowInsetsListener((v,w)->{
            v.setPadding(w.getSystemWindowInsetLeft(),w.getSystemWindowInsetTop(),w.getSystemWindowInsetRight(),w.getSystemWindowInsetBottom());return w;});
        page=new LinearLayout(this); page.setOrientation(LinearLayout.VERTICAL);
        page.setPadding(dp(15),dp(12),dp(15),dp(26)); scroll.addView(page);
        TextView title=label("Duck",32);title.setTypeface(Typeface.DEFAULT_BOLD);
        android.graphics.drawable.Drawable icon=getDrawable(R.mipmap.duck);
        icon.setBounds(0,0,dp(48),dp(48));title.setCompoundDrawables(icon,null,null,null);title.setCompoundDrawablePadding(dp(12));
        label("SAMcalc 3.3   /   OFFLINE",13).setTextColor(teal);
        button(row(),"Guess my number",true,this::chooseGame);
        button(row(),"Copy complete guide for AI",true,()->guide("Complete"));
        LinearLayout guides=row();
        for(String k:new String[]{"Scientific","Research"})button(guides,k+" guide",false,()->guide(k));
        label("Paste the guide into your chat. Copy the suggested commands back here to review them.",14);
        LinearLayout actions=row();
        button(actions,"Paste from AI",false,this::paste);
        button(actions,"Examples",false,()->{
            String[] samples={"sqrt(2)","sin(pi/6)","capacity 49","forecast UUDU","observe 00 01 10 11 | 0 0 1 1 | 1"};
            new AlertDialog.Builder(this).setTitle("Try a calculation").setItems(samples,(d,i)->entry.setText(samples[i])).show();
        });
        entry=new EditText(this);entry.setHint("sqrt(2)");entry.setMinLines(2);
        entry.setInputType(InputType.TYPE_CLASS_TEXT|InputType.TYPE_TEXT_FLAG_MULTI_LINE|InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
        entry.setTypeface(Typeface.MONOSPACE);entry.setTextColor(ink);entry.setHintTextColor(0xff597080);
        entry.setBackground(box(0xffffffff));entry.setPadding(dp(14),dp(14),dp(14),dp(14));page.addView(entry);
        for(String[] keys:new String[][]{{"sqrt(","sin(","cos(","log(","pi"},{"(",")","^","*","/","+","-"}}){
            LinearLayout r=row();
            for(String key:keys)button(r,key,false,()->{
                entry.requestFocus();int a=entry.getSelectionStart(),b=entry.getSelectionEnd();
                entry.getText().replace(Math.min(a,b),Math.max(a,b),key);
            });
        }
        LinearLayout controls=row();
        precision=button(controls,"32 digits",false,()->{
            String[] list={"16","32","64","128","256"};
            new AlertDialog.Builder(this).setTitle("Significant digits").setItems(list,(d,i)->{
                digits=Integer.parseInt(list[i]);precision.setText(digits+" digits");reset();}).show();
        });
        button(controls,"Calculate",true,this::runCalc);
        output=label("",15);output.setTypeface(Typeface.MONOSPACE);output.setTextIsSelectable(true);
        copy=button(row(),"Copy result for AI",false,()->share(output.getText().toString()));
        label("Only the selected guide or displayed receipt is copied. Review it before sharing.",13);
        entry.addTextChangedListener(new TextWatcher(){
            public void beforeTextChanged(CharSequence s,int a,int b,int c){}
            public void onTextChanged(CharSequence s,int a,int b,int c){}
            public void afterTextChanged(Editable s){reset();}
        });
        reset(); page.setFocusableInTouchMode(true);page.requestFocus();setContentView(scroll);
    }
    @Override public void onDestroy(){serial++;worker.shutdownNow();super.onDestroy();}
}
