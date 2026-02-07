import pandas as pd
import argparse
import sys
import os


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        'input1',
        type=str,
        help='respondent_contact.csv'
    )

    parser.add_argument(
        'input2',
        type=str,
        help='respondent_other.csv'
    )

    parser.add_argument(
        'output',
        type=str,
        help='output'
    )

    args = parser.parse_args()

    try:
        print(f"read: {args.input1}")
        contact_df = pd.read_csv(args.input1)

        print(f"read: {args.input2}")
        other_df = pd.read_csv(args.input2)

        if 'respondent_id' not in contact_df.columns:
            print("error: respondent_contact.csv dismissed 'respondent_id' row")
            sys.exit(1)

        if 'id' not in other_df.columns:
            print("error: respondent_other.csv dismissed 'id' row")
            sys.exit(1)

        print("combine two dataset...")
        merged_df = pd.merge(
            contact_df,
            other_df,
            left_on='respondent_id',
            right_on='id',
            how='inner'
        )

        if 'id' in merged_df.columns:
            merged_df = merged_df.drop(columns=['id'])

        print("delete missing columns...")
        initial_rows = len(merged_df)
        cleaned_df = merged_df.dropna()
        rows_removed_na = initial_rows - len(cleaned_df)
        print(f"delete {rows_removed_na} ")

        if 'job' in cleaned_df.columns:

            mask = cleaned_df['job'].str.contains('insurance', case=False, na=False)
            filtered_df = cleaned_df[~mask]
            rows_removed_job = len(cleaned_df) - len(filtered_df)

        else:
            filtered_df = cleaned_df
            print("error")

        # 确保只包含所需的7列并按照正确顺序
        required_columns = ['respondent_id', 'name', 'address', 'phone', 'job', 'company', 'birthdate']

        # 检查是否所有必需的列都存在
        missing_cols = [col for col in required_columns if col not in filtered_df.columns]
        if missing_cols:
            print(f"error: missing required columns: {missing_cols}")
            sys.exit(1)

        # 选择并重新排序列
        final_df = filtered_df[required_columns]

        # Task 4: 打印输出文件形状
        print(f"\noutput shape: {final_df.shape}")
        print(f"rows: {final_df.shape[0]}, columns: {final_df.shape[1]}")

        print(f"save after cleaning data: {args.output}")

        output_dir = os.path.dirname(args.output)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # 保存数据
        final_df.to_csv(args.output, index=False)

        print(f"\nfinished")

    except FileNotFoundError as e:
        print(f"error: can not find - {e}")
        sys.exit(1)
    except pd.errors.EmptyDataError:
        print("error: empty dataset")
        sys.exit(1)
    except Exception as e:
        print(f"error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

