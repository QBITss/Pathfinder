use regex::Regex;

fn main(){

    let classical_re: Regex = Regex::new(r"\d{8}_[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+){0,3}_(\d{2}|Final|Draft)\.[a-zA-Z0-9]+").unwrap();
    let image_re: Regex = Regex::new(r"^\d{8}_[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+){0,3}_(\d{3})\.(png|jpg|jpeg|gif|svg|webp|tiff)$").unwrap();
    let archives_re: Regex = Regex::new(r"^\d{8}_[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+){0,3}_(\d{2}|Final|Draft)(\.[a-zA-Z0-9]+){1,2}$").unwrap();
    let directory_re: Regex = Regex::new(r"^\d{8}_[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+){0,3}$").unwrap();


    assert!(classical_re.is_match());
    assert!(image_re.is_match());
    assert!(archives_re.is_match());
    assert!(directory_re.is_match());
}